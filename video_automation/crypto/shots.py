"""Photo-driven crypto shorts — the site's own images, cut to the narration.

The drone channel's one hard lesson is that the angle beats the footage, and the
crypto skill's is that volume is the failure mode. Both point the same way: the
picture here is not the product, but it is what buys the seconds the script needs
to land. Text on a gradient does not hold a viewer for thirty seconds.

Every image comes from `crypto-wiki/public/images` — already licensed, already on
brand, and already attached to the post the short is built from. Nothing is
fetched from a stock API. That also sidesteps the pattern both platforms suppress,
which is an AI voice read over generic stock loops.

**The site's images are small.** Most are 700-1200px wide and all are landscape,
so none of them can fill a 1080x1920 frame without a 3x upscale. The fix is the
blurred-fill layout: the same image scaled to cover the frame and heavily
blurred, with the sharp copy laid over it at its honest size. The frame is full
of picture, nothing is upscaled past about 1.4x, and the blur hides that the
backdrop is a stretch.

Motion comes from a slow Ken Burns on both layers at different rates, so the
sharp image and its own blurred backdrop separate. As everywhere else in this
repo, the moves are subpixel — at these speeds integer steps read as judder.
"""

from __future__ import annotations

import math
import subprocess
from dataclasses import dataclass, field
from pathlib import Path

import cv2
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

from ..core import backdrop, guard
from ..core.brand import CRYPTO, Brand
from ..core.draw import cover as _cover
from ..core.draw import ease_out as _ease_out
from ..core.draw import mark as _mark
from ..core.draw import shadow_text
from ..core.draw import partial as _partial
from ..core.draw import subpixel as _subpixel
from ..core.frame import VERTICAL, Frame
from ..core import transitions
from ..core.vertical import FONT_CAPTION, FONT_CAPTION_INDEX

# thecrypto.wiki's palette, from the site's `config/theme.json`.
#
# **These are no longer what the drawing reads.** `PhotoShot` and
# `ChecklistShot` both take a `Brand` now and default it to `CRYPTO`, whose
# values are these exactly — so the shipped crypto shorts are unchanged, and
# the same two objects render on brand for tinnitushelp.me instead of putting
# this gold on somebody else's video. They are kept as names because the
# palette is worth stating once in the file that is named after the site.
GOLD = CRYPTO.primary           # #e5c200 — primary and border
BODY = CRYPTO.bg                # #171717
PANEL = CRYPTO.panel            # #2f2f2f

SITE_IMAGES = Path.home() / "Coding/crypto-wiki/public/images"
LOGO = SITE_IMAGES / "logo.png"

# Everything below takes a `frame` and defaults to VERTICAL, so the shipped
# shorts are untouched while the same code can render 16:9 for long form. The
# safe box, the caption floor and the watermark placement all live on the frame
# — they are properties of the platform the piece is going to, not of this
# module, and hardcoding the vertical ones here is what made them look like
# constants of the format.

XFADE = 0.45                    # shot-to-shot crossfade


@dataclass
class Shot:
    """One beat of picture. Either an image from the site, or a drawn graphic.

    `hold` is filled in by `plan_shots` from the measured narration — a shot
    lasts exactly as long as the sentence it illustrates, so the picture can
    never drift out of step with the voice.
    """
    image: Path | None = None
    graphic: str | None = None          # "checklist", or None for a photo
    payload: tuple = ()
    backdrop: Path | None = None        # photo behind a drawn beat
    picture: Path | None = None         # photo *beside* one, in the landscape
                                        # split layout — see longform/beats.py
    clip: Path | None = None            # a video file — see longform/clip.py
    clip_at: float = 0.0                # seconds to skip into that clip
    clip_ax: float = 0.5                # where the cover-crop sits horizontally
    clip_ay: float = 0.5                # ...and vertically. 0 = left/top, 1 =
                                        # right/bottom, 0.5 = centred, which is
                                        # what every clip did before this
                                        # existed. See `longform/clip.py`; it
                                        # matters almost only in 9:16, where a
                                        # 16:9 source loses ~68% of its width.
    note: tuple[str, str] | None = None  # a small figure card on a clip —
                                        # ("92 dB", "music over a train").
                                        # See `longform/clip.py`; this is the
                                        # quiet sibling of `payload`'s big
                                        # centred statement.
    reveals: list[float] | None = None  # absolute times, one per checklist item
    marks: list[float] | None = None    # when each item's verdict lands
    zoom: float = 1.12                  # Ken Burns travel over the whole shot
    pan: tuple[float, float] = (0.0, 0.0)
    aspect: float = 1.15                # target crop shape, w:h
    bias: float = 0.5                   # vertical crop position, 0 top 1 bottom
    start: float = 0.0
    hold: float = 0.0
    xfade: float | None = None          # override the transition length out of
                                        # this shot; 0.0 cuts.
    transition: str | None = None       # "dissolve" | "push". See `render_shots`.
    inset: tuple | None = None          # (path, where[, scale]) - a real still
                                        # over this shot: a logo bug, a press
                                        # still, a ticker card. See
                                        # `longform/overlay.InsetOverlay`.
    name: str | None = None             # a person's photograph shown whole and
                                        # smaller, over its own blurred copy,
                                        # with this name on a pill under it
                                        # (2026-11-04) - never a cropped face.
    samples: tuple | None = None        # a sound sample per reveal, played in
                                        # the pause after it is named - see
                                        # `core/samples.py`. None plays nothing.
    # On a still (`image=`) only, all off by default - an approved cut renders
    # byte for byte as it did (2026-11-05, `footage.md`, "A still can move in
    # depth"). Each needs `python -m video_automation vision fetch` once.
    parallax: float = 0.0               # 1.0 = the standard depth move: near
                                        # things travel and grow more than far
    isolate: float = 0.0                # 1.0 = the room dims and softens over
                                        # the first part of the shot, the
                                        # subject stays as it is
    pop: bool = False                   # the subject's head breaks out over
                                        # the photo's top edge (a framed photo)
    # Any shot: a GPU effect on its own frames, before captions and the mark
    # go on - "bloom", "leak", "aberration", "vignette", ("leak", 0.6), or a
    # list chained in order (`core/shaderfx.py`). None creates no GL context.
    shader: "str | tuple | list | None" = None
    # Any shot: shown inside a window over the brand background -
    # "browser", "player", "terminal", or (kind, text) for the address, the
    # recording's caption or the typed command (`core/window.py`, 2026-11-10).
    window: "str | tuple | None" = None
    # Any shot: an editor's mark over it - ("wrong", "Says nothing") draws a
    # red cross and drains the colour, ("right", "Names it") a green tick -
    # landing `verdict_at` of the way in (`core/verdict.py`, 2026-11-21).
    verdict: "str | tuple | None" = None
    verdict_at: float = 0.45
    # Long form: False hides the subtitles under this shot's sentences - a
    # list the viewer reads on screen, the `say` beat's big type (2026-11-27,
    # his review: "where we list the steps remove the captions, because we
    # already see them").
    subtitle: bool = True
    # A drawn beat: every item up at once, on its first caption (2026-11-27,
    # his review: "show all cards already on the screen" - a list shown
    # before, now recalled).
    together: bool = False
    # Any shot: a blinking red "REC" dot in the frame's top right - a page
    # being read aloud, recorded (`core/rec.py`, 2026-11-24).
    rec: bool = False
    # A clip shot: the place-sound under it, by name (`core/ambience.BEDS`),
    # in place of the one its stock folder suggests; "" for none (2026-11-24,
    # "unrelated background sfx, add something digital or binary sounding").
    ambience: str | None = None
    # A drawn beat with no photograph: its 3D emblem ("microphone", "chart",
    # ... `core/emblem3d.OBJECTS`), "arcs" for the old drawing, None for the
    # video's own (2026-11-21).
    emblem: str | None = None
    ground: str | None = None           # "grid": a drawn beat on the dark
                                        # ruled ground (`beats.base.grid_ground`)
    # A clip that is already a finished picture - a `core/screenrec.py`
    # render - plays as it is: no grade toward the stills (it would grey the
    # type), no push-in (it has its own camera). 2026-11-21.
    raw: bool = False
    # Long form: the caption of its sentence this shot starts on, instead of
    # the sentence's start - the shot before holds until then. A chapter
    # named mid-sentence ("the first mistake was | the picture") comes up on
    # the word, not before it (2026-11-23).
    cue: int | None = None
    # Sounds of its own: `(when, cue)`, `when` seconds after the shot starts
    # or `("r", k, off)` after its k-th caption starts (2026-12-07: the
    # dramatic hit landing on the first race picture). `beats.lesson.extra_cues`.
    sfx: tuple = ()


def plan_shots(shots: list[Shot], spans: list[tuple[float, float]]) -> list[Shot]:
    """Give each shot the span of the sentence it belongs to.

    One shot per sentence, not per caption. Cutting on every caption chunk is
    two or three cuts a second, which reads as a montage rather than as a piece
    with something to say.
    """
    if len(shots) != len(spans):
        raise ValueError(f"{len(shots)} shots for {len(spans)} sentences — "
                         f"they must correspond one to one")
    for shot, (a, b) in zip(shots, spans):
        shot.start, shot.hold = a, b - a
    return shots


# --- the frame -----------------------------------------------------------


def _name_pill(name: str, frame: Frame, brand: Brand) -> Image.Image:
    """The reel's label pill - DIN Condensed caps, tracked, on `Brand.band`
    - for a named portrait, so the two read as one family."""
    from PIL import ImageFont
    size = int(frame.w * (0.050 if frame.h > frame.w else 0.024))
    f = ImageFont.truetype("/System/Library/Fonts/Supplemental/DIN Condensed Bold.ttf", size)
    text = name.upper()
    probe = ImageDraw.Draw(Image.new("RGB", (4, 4)))
    track = size * 0.12
    tw = sum(probe.textlength(c, font=f) for c in text) + track * (len(text) - 1)
    bb = probe.textbbox((0, 0), "H", font=f)
    cap = bb[3] - bb[1]
    pw, ph = tw + size * 1.1, cap + size * 0.75
    pill = Image.new("RGBA", (int(pw) + 2, int(ph) + 2), (0, 0, 0, 0))
    d = ImageDraw.Draw(pill)
    fill = brand.band or brand.primary
    d.rounded_rectangle([0, 0, pw, ph], radius=int(ph * 0.22), fill=(*fill, 255))
    x = (pw - tw) / 2
    for c in text:
        d.text((x, (ph - cap) / 2 - bb[1]), c, font=f, fill=(*brand.band_ink, 255))
        x += d.textlength(c, font=f) + track
    return pill


class PhotoShot:
    """A prepared image shot. Layers are built once; frames are cheap crops."""

    # How much clear air the photo's gold hairline leaves under the watermark
    # when it has to dodge it. Small on purpose: this is a nudge, not a layout.
    #
    # **Every pixel here is paid for twice** — once as dead space above the
    # picture, and again as size, because a photo too tall for the remaining
    # band is scaled into it. That is invisible under a 33px wordmark and very
    # visible under a 110px lockup, which is why it came down from 16.
    LOGO_CLEAR = 10

    def __init__(self, path: Path, zoom: float, pan: tuple[float, float],
                 aspect: float = 1.15, bias: float = 0.5,
                 frame: Frame = VERTICAL,
                 logo_box: tuple[int, int, int, int] | None = None,
                 brand: Brand = CRYPTO, name: str | None = None,
                 parallax: float = 0.0, isolate: float = 0.0,
                 pop: bool = False):
        src = Image.open(path).convert("RGB")
        self.name = name
        self.parallax, self.isolate, self.pop = float(parallax), float(isolate), bool(pop)
        if self.pop and self.parallax:
            raise ValueError(
                f"{path}: pop= and parallax= cannot share a shot - the head "
                f"above the frame and the picture under it would move apart")
        self.zoom, self.pan = zoom, pan
        self.frame = frame
        # The hairline is the site's accent, so it is the brand's. It was
        # thecrypto.wiki's gold as a module constant, which meant every
        # photograph in a tinnitus article short carried a gold edge — a bug
        # that raised nothing and is only visible in the frame.
        self.brand = brand
        # Per-frame, not per-class: the ceiling is about how large the frame is
        # actually drawn on a phone, and 16:9 is drawn at roughly half the
        # linear size of 9:16. See `core/frame.py`.
        self.MAX_UPSCALE = frame.max_upscale

        # Backdrop: cover the frame with headroom for the move, then blur hard
        # enough that the upscale is invisible. The blur radius scales with the
        # upscale factor, because a 400px source stretched to 1080 needs far
        # more hiding than a 1200px one.
        pad = int(200 * zoom)
        up = max(1.0, (frame.w + pad) / src.width)
        back = _cover(src, frame.w + pad, frame.h + pad)
        back = back.filter(ImageFilter.GaussianBlur(28 + 14 * up))
        self.back = np.asarray(back)
        # Dimmed, so the sharp copy sits forward instead of competing with a
        # full-brightness copy of itself.
        self.back = (self.back * 0.42).astype(np.uint8)

        # Crop toward a taller shape before scaling. Every image on the site is
        # landscape, so at full width the sharp strip is only about a third of a
        # 9:16 frame and the other two thirds are blur. Cropping in gives the
        # photograph half the frame or better.
        #
        # How far it can crop is bounded by resolution, not by taste: cropping
        # narrows the source, which raises the upscale needed to reach 1080.
        # `MAX_UPSCALE` is the real constraint and the aspect target yields to it.
        #
        # **In a landscape frame this pressure mostly disappears**, and `aspect`
        # wants to be near `frame.aspect` (1.78) rather than the vertical 1.15 —
        # cropping a landscape source *taller* than the frame it is going into
        # would reintroduce the very blur band the crop exists to remove.
        crop_w = min(src.width, src.height * aspect)
        crop_w = min(src.width, max(crop_w, frame.w / self.MAX_UPSCALE))
        crop_h = min(src.height, crop_w / aspect)
        if name:
            # **A named portrait is shown whole** (2026-11-04): full-bleed
            # 16:9 cropped Dorsey's, Durov's and the twins' heads. No crop,
            # sized to ~two thirds of the frame, the blurred copy behind.
            crop_w, crop_h = src.width, src.height
        left = (src.width - crop_w) / 2
        top = (src.height - crop_h) * bias
        crop = src.crop((int(left), int(top),
                         int(left + crop_w), int(top + crop_h)))

        target_w = min(int(frame.w * zoom), int(crop.width * self.MAX_UPSCALE))
        if name:
            portrait = frame.h > frame.w
            fit = min(frame.w * (0.84 if portrait else 0.62) / crop.width,
                      frame.h * (0.48 if portrait else 0.64) / crop.height)
            target_w = min(int(crop.width * fit * zoom),
                           int(crop.width * self.MAX_UPSCALE))
        self.sharp = crop.resize(
            (target_w, max(1, int(crop.height * target_w / crop.width))),
            Image.LANCZOS)

        # The still effects (`core/stillfx.py`), all off by default. Their
        # maps come from the *whole* source, cached by content, then take the
        # same crop and scale as the picture - so a re-cut that changes zoom
        # or aspect never re-runs a model.
        self.depth_move = self.pop_layer = self.alpha = None
        box = (int(left), int(top), int(left + crop_w), int(top + crop_h))
        full = self.sharp.size
        alpha = depth = None
        if self.isolate or self.pop or self.parallax:
            from ..core import vision

            def fit(m):
                c = m[box[1]:box[3], box[0]:box[2]]
                return cv2.resize(c, full, interpolation=cv2.INTER_LINEAR)
            if self.isolate or self.pop:
                alpha = fit(vision.matte(src))
            if self.parallax:
                depth = fit(vision.depth(src))
        self.pop_cut = 0
        if self.pop:
            from ..core.stillfx import pop_cut
            cut = pop_cut(alpha)
            if cut:
                # The frame drops to `cut`; the full picture, keyed by the
                # matte, is what rises over its top edge in `draw`.
                self.pop_cut = cut
                self.pop_layer = np.dstack(
                    [np.asarray(self.sharp), (alpha * 255).astype(np.uint8)])
                self.sharp = self.sharp.crop((0, cut, full[0], full[1]))
                alpha = alpha[cut:]
            else:
                print(f"  ! pop: no subject found in {Path(path).name} - "
                      f"shown as a plain photo")
        before = self.sharp.size

        self.dy = 0.0 if name else self._dodge(logo_box, frame)
        self.pill = _name_pill(name, frame, brand) if name else None
        # After the dodge, which may have resized it. `draw` warps this array
        # directly rather than resizing a PIL image per frame.
        self.sharp_px = np.ascontiguousarray(np.asarray(self.sharp))

        if self.sharp.size != before:           # the dodge shrank the picture
            k = self.sharp.width / before[0]
            if self.pop_layer is not None:
                self.pop_layer = cv2.resize(
                    self.pop_layer, (self.sharp.width,
                                     int(round(self.pop_layer.shape[0] * k))),
                    interpolation=cv2.INTER_AREA)
                self.pop_cut = int(round(self.pop_cut * k))
        size = self.sharp.size
        if alpha is not None:
            self.alpha = cv2.resize(alpha, size, interpolation=cv2.INTER_LINEAR)
        if self.isolate:
            from ..core.stillfx import isolate_room
            self.room = isolate_room(self.sharp_px)
        if depth is not None:
            from ..core.stillfx import DepthMove
            depth = depth if self.pop_cut == 0 else depth[self.pop_cut:]
            self.depth_move = DepthMove(
                cv2.resize(depth, size, interpolation=cv2.INTER_LINEAR),
                self.parallax, zoom, pan)
        self._fx = bool(self.isolate or self.depth_move is not None
                        or self.pop_layer is not None)

    def _dodge(self, logo_box, frame: Frame) -> float:
        """How far to push the whole shot down to clear the watermark.

        **A photograph that does not fill the frame carries a gold hairline
        along its top edge, and that line ran straight under the wordmark** —
        two graphics crossing, which reads as a mistake rather than as framing.
        A photo big enough to bleed off the top has no line up there at all, so
        it needs nothing: that is the "leave the full screen as it is" half of
        the rule.

        Two things this deliberately does *not* do:

        * **It is a constant offset, not a per-frame clamp.** `y` travels across
          the shot, so clamping each frame would hold the picture still against
          the floor and then release it — a stutter in the middle of a Ken Burns
          move. The offset is computed from the extreme of the travel and the
          motion is preserved exactly.
        * **It only fires when the photo actually reaches the mark**, in both
          axes. A shot whose top edge is already below the wordmark, or whose
          picture sits to the right of it, is left byte-for-byte alone — which
          is what keeps the shipped vertical shorts reproducible, since a 9:16
          frame puts its mark at y=268 and its photograph 200px below that.

        **A photo too tall to fit under the mark is shrunk, not shoved.** A pure
        translation, on a picture that already reached within 60px of the frame
        edge, pushes its lower edge off screen — so the bottom hairline vanishes
        part-way through the shot, which is a second artifact traded for the
        first. Scaling into the band that is actually available keeps both edges
        drawn for the whole shot, and it costs a few percent of size on what is
        a downscale of the source either way.
        """
        if logo_box is None:
            return 0.0
        lx, ly, lw, lh = logo_box
        floor = ly + lh + self.LOGO_CLEAR

        def extremes():
            # x, y and h all travel with `f`, and not necessarily together, so
            # sample rather than assuming the extreme sits at an endpoint.
            boxes = [self._place(i / 10) for i in range(11)]
            return (min(y for _, y, _, _ in boxes),
                    max(y + h for _, y, _, h in boxes),
                    min(x for x, _, _, _ in boxes),
                    max(x + w for x, _, w, _ in boxes),
                    max(h for _, _, _, h in boxes))

        top, bottom, left, right, tall = extremes()
        if top <= 0 or top >= floor:        # bleeds off the top, or already clear
            return 0.0
        if right <= lx or left >= lx + lw:  # the mark is not over the picture
            return 0.0

        # Less the hairline's own width: a bottom edge landing exactly on
        # `frame.h` fails the `edge < fr.h` test and the line is not drawn at
        # all, which is the artifact this branch exists to prevent.
        band = frame.h - floor - 3
        if tall > band:
            k = band / tall
            self.sharp = self.sharp.resize(
                (max(1, int(self.sharp.width * k)),
                 max(1, int(self.sharp.height * k))), Image.LANCZOS)
            top, bottom, left, right, tall = extremes()

        # Never trade the bottom edge for the top one: if a shot still cannot
        # fit, take the largest push that keeps the lower hairline on screen.
        return max(0.0, min(floor - top, frame.h - bottom))

    def _place(self, f: float) -> tuple[float, float, float, float]:
        """The photograph's box at `f`, before the watermark dodge."""
        k = 1.0 + (self.zoom - 1.0) * f
        w = self.sharp.width / self.zoom * k
        h = self.sharp.height / self.zoom * k
        x = (self.frame.w - w) / 2 + self.pan[0] * (f - 0.5) * self.frame.w
        y = (self.frame.h - h) / 2 + self.pan[1] * (f - 0.5) * self.frame.h
        return x, y, w, h

    def photo_box(self, f: float = 0.5) -> tuple[float, float, float, float]:
        """Where the sharp photograph sits at `f`. Captions key off this."""
        x, y, w, h = self._place(f)
        return x, y + self.dy, w, h

    def draw(self, f: float) -> Image.Image:
        """`f` runs 0..1 across the shot.

        **The sharp layer's scale and translation are one float affine.** They
        used to be three separate integer steps — `int()` on the width, `int()`
        on the height, `round()` on the paste — and the two axes therefore
        crossed their rounding boundaries on *different frames*. The picture
        grew a pixel taller on one frame and a pixel wider three frames later,
        which is visible as a stutter and reads as the image lagging its own
        move. It is the same fault the video path had, and it has the same fix:
        `warpAffine` does the scale and the offset together, at subpixel
        precision, so both edges move continuously and in step.

        It was latent for as long as the photographs bled off the frame — an
        edge you cannot see cannot be seen to jump. Bringing both edges inside
        the frame, so the hairline clears the watermark, is what exposed it.
        """
        if self._fx:
            return self._draw_fx(f)
        # Backdrop drifts one way, sharp layer the other. Opposed moves at
        # different rates is what makes a still photograph read as a shot.
        fr = self.frame
        bx = (self.back.shape[1] - fr.w) * (0.5 + 0.42 * (f - 0.5))
        by = (self.back.shape[0] - fr.h) * (0.5 - 0.42 * (f - 0.5))
        canvas = np.ascontiguousarray(_subpixel(self.back, bx, by, fr.w, fr.h))

        # The sharp copy zooms slightly and slides along `pan`, in floats.
        x, y, w, h = self.photo_box(f)
        s = w / self.sharp_px.shape[1]
        m = np.float32([[s, 0.0, x], [0.0, s, y]])
        # BORDER_TRANSPARENT leaves the backdrop untouched outside the photo,
        # so this composites in one pass with no mask and no integer paste.
        cv2.warpAffine(self.sharp_px, m, fr.size, dst=canvas,
                       flags=cv2.INTER_LANCZOS4,
                       borderMode=cv2.BORDER_TRANSPARENT)

        # A hairline in the site's own accent along the photo's edges, which reads as
        # deliberate framing rather than as an image that failed to fill.
        # Drawn with `shift`, which is cv2's fixed-point subpixel form: a line
        # snapped to whole pixels under a picture that is not would reintroduce
        # exactly the judder the warp just removed.
        SH, u = 4, 16.0
        for edge in (y, y + h):
            if 0 < edge < fr.h:
                # Only across the photograph, not the whole frame. Drawn full
                # width it read as a band the picture was supposed to fill, which
                # made a narrow source look like a rendering bug.
                cv2.line(canvas,
                         (int(round(x * u)), int(round(edge * u))),
                         (int(round((x + w) * u)), int(round(edge * u))),
                         self.brand.primary, 3, lineType=cv2.LINE_AA, shift=SH)
        out = Image.fromarray(canvas)
        if self.pill is not None:
            # The name rides the photograph's bottom edge, centred.
            px = int(x + w / 2 - self.pill.width / 2)
            py = int(y + h - self.pill.height / 2)
            out.paste(self.pill, (px, py), self.pill)
        return out

    def _draw_fx(self, f: float) -> Image.Image:
        """`draw` with `parallax`, `isolate` or `pop` on (`core/stillfx.py`).

        The same backdrop drift, the same float photo box, the same hairline
        and pill as `draw`, so a shot with an effect cuts against its
        neighbours exactly as a plain one does. Kept as its own method rather
        than threaded through `draw`, so the shipped path cannot change.
        """
        from ..core import stillfx
        fr = self.frame
        bx = (self.back.shape[1] - fr.w) * (0.5 + 0.42 * (f - 0.5))
        by = (self.back.shape[0] - fr.h) * (0.5 - 0.42 * (f - 0.5))
        canvas = np.ascontiguousarray(_subpixel(self.back, bx, by, fr.w, fr.h))

        x, y, w, h = self.photo_box(f)
        sh, sw = self.sharp_px.shape[:2]
        s = w / sw
        src = self.sharp_px
        if self.isolate:
            # The mix holds once the ramp is done, so it is only recomputed
            # when its weight actually changes.
            wgt = round(stillfx.isolate_weight(f, self.isolate), 4)
            if getattr(self, "_iso", (None,))[0] != wgt:
                self._iso = (wgt, stillfx.isolate_blend(src, self.room,
                                                        self.alpha, wgt))
            src = self._iso[1]

        if self.depth_move is None:
            m = np.float32([[s, 0.0, x], [0.0, s, y]])
            cv2.warpAffine(src, m, fr.size, dst=canvas,
                           flags=cv2.INTER_LANCZOS4,
                           borderMode=cv2.BORDER_TRANSPARENT)
        else:
            # Only the photo's own box is remapped. Its coverage comes from
            # the same float affine as the plain path, so the edges keep
            # their subpixel position and the hairline still sits on them.
            x0, y0 = max(0, int(math.floor(x))), max(0, int(math.floor(y)))
            x1 = min(fr.w, int(math.ceil(x + w)))
            y1 = min(fr.h, int(math.ceil(y + h)))
            if x1 > x0 and y1 > y0:
                X, Y = np.meshgrid(np.arange(x0, x1, dtype=np.float32),
                                   np.arange(y0, y1, dtype=np.float32))
                u, v = self.depth_move.sample((X - x) / s, (Y - y) / s, f)
                roi = cv2.remap(src, u, v, cv2.INTER_CUBIC,
                                borderMode=cv2.BORDER_REFLECT)
                m = np.float32([[s, 0.0, x - x0], [0.0, s, y - y0]])
                cover = cv2.warpAffine(np.full((sh, sw), 255, np.uint8), m,
                                       (x1 - x0, y1 - y0),
                                       flags=cv2.INTER_LINEAR)
                a = (cover.astype(np.float32) / 255.0)[:, :, None]
                part = canvas[y0:y1, x0:x1]
                canvas[y0:y1, x0:x1] = (roi * a + part * (1.0 - a)).astype(np.uint8)

        SH, u16 = 4, 16.0
        for edge in (y, y + h):
            if 0 < edge < fr.h:
                cv2.line(canvas,
                         (int(round(x * u16)), int(round(edge * u16))),
                         (int(round((x + w) * u16)), int(round(edge * u16))),
                         self.brand.primary, 3, lineType=cv2.LINE_AA, shift=SH)

        if self.pop_layer is not None:
            # The full picture, keyed by its matte, placed so its row `cut`
            # lands on the frame's top edge - and drawn only above that edge
            # (plus the hairline's width), so the head crosses the line and
            # everything inside the frame is still the photograph itself.
            top = y - self.pop_cut * s
            r0, r1 = max(0, int(math.floor(top))), min(fr.h, int(math.ceil(y + 3)))
            if r1 > r0:
                m = np.float32([[s, 0.0, x], [0.0, s, top - r0]])
                rgba = cv2.warpAffine(self.pop_layer, m, (fr.w, r1 - r0),
                                      flags=cv2.INTER_LINEAR,
                                      borderMode=cv2.BORDER_CONSTANT)
                a = rgba[:, :, 3:4].astype(np.float32) / 255.0
                part = canvas[r0:r1]
                canvas[r0:r1] = (rgba[:, :, :3] * a + part * (1.0 - a)).astype(np.uint8)

        out = Image.fromarray(canvas)
        if self.pill is not None:
            px = int(x + w / 2 - self.pill.width / 2)
            py = int(y + h - self.pill.height / 2)
            out.paste(self.pill, (px, py), self.pill)
        return out



# --- the drawn beat ------------------------------------------------------

class ChecklistShot:
    """A list that fills in on the voice, then gets judged.

    The one beat that is drawn rather than photographed, and the reason the
    format is not stock-footage-with-narration: it shows the argument instead of
    illustrating it.

    **Two phases, and the split is what makes it play rather than just read.**
    Items appear as plain white options on `reveals` — absolute times taken from
    the caption spans, so a line appears exactly as it is spoken. Nothing is
    marked yet, so for those few seconds the list is a genuine open question.
    Then, in the pause after the last option, the verdicts land one at a time on
    `marks`: cross, cross, cross, tick. Marking each item as it arrived answered
    the question before it had been asked, and the beat had no payoff.

    Both the strike-through and the marks *draw on* over ~0.16s rather than
    appearing whole. At this size an instant strike reads as a rendering glitch;
    a line that travels reads as something being crossed out.

    It draws over a photograph, dimmed and blurred, rather than over flat black.
    A flat panel for six seconds in the middle of a photo-driven piece reads as
    the video having stopped, and it left the frame mostly empty.

    **Every colour comes from `brand`**, which defaults to `CRYPTO` and so
    reproduces the shipped shorts exactly. It used to take thecrypto.wiki's
    palette from module constants, which made this — the strongest beat in the
    format, and the vertical-native one — unusable on tinnitushelp.me: it would
    have rendered a gold title, gold ticks and a gold-tinted grid on a purple
    brand, and nothing would have raised. `grid`, `steps` and `bars` already
    took a brand; this is the last drawn object that did not.
    """

    DRAW = 0.16                 # how long a mark or a strike takes to draw on
    POP = 0.14                  # an item's entrance

    def __init__(self, items: list[tuple[str, bool]], title: str = "",
                 flow: bool = False, strike: bool = True,
                 backdrop: Path | None = None,
                 reveals: list[float] | None = None,
                 marks: list[float] | None = None,
                 start: float = 0.0, hold: float = 1.0,
                 font_path: str = FONT_CAPTION,
                 font_index: int = FONT_CAPTION_INDEX,
                 frame: Frame = VERTICAL,
                 brand: Brand = CRYPTO):
        self.brand = brand
        self.items = items
        self.title = title
        # `flow` changes nothing here — the drawing only ever reads `marks`.
        # It is accepted so it can travel as the payload's third element, and
        # `build.py` turns it into a `marks` list that lands each verdict just
        # after the word that earns it instead of all of them in a later pause.
        # Use it when the narration says the verdict itself ("Not the graphics
        # cards"), and leave it off when the narration only asks.
        self.flow = flow
        # `strike=False`: the X alone, no line through the words (2026-12-08).
        self.strike = strike
        self.reveals = reveals
        self.marks = marks
        self.start, self.hold = start, hold
        self.frame = frame
        self.font = ImageFont.truetype(font_path, 54, index=font_index)
        self.title_font = ImageFont.truetype(font_path, 40, index=font_index)

        self.back = None
        if backdrop is not None and Path(backdrop).exists():
            im = _cover(Image.open(backdrop).convert("RGB"), frame.w, frame.h)
            im = im.filter(ImageFilter.GaussianBlur(30))
            # 0.30 was measured against the real frame and came out barely
            # distinguishable from flat black, which was the thing this backdrop
            # exists to avoid. The white type carries a 3px stroke, so it can
            # afford a backdrop with something visible in it.
            self.back = (np.asarray(im) * 0.5).astype(np.uint8)

    def at(self, f: float) -> float:
        """This beat's `f` as an absolute timeline second."""
        return self.start + f * self.hold

    def draw(self, f: float) -> Image.Image:
        fr, br = self.frame, self.brand
        bg = backdrop.get(br.backdrop)
        if self.back is not None:
            out = Image.fromarray(self.back.copy())
        elif bg is not None:
            # **The brand background, not a ruled grid.** This beat was the
            # last drawn object still painting `int((f * 40) % 96)` lines - the
            # whole-pixel drift that `core/backdrop.py` exists to have removed,
            # and the graph paper that was behind every beat on both channels.
            # It was missed when the rest moved because `render_shots` builds
            # it directly rather than through `longform.beats`, so it never saw
            # a `Brand.backdrop`; the visible symptom was a short whose
            # `checklist` drew a navy grid and whose `bars` ten seconds later
            # drew the brand's own loop.
            #
            # **Sampled by timeline seconds like everywhere else** - `at(f)`
            # here, not `f` - so the loop runs at one rate across the video and
            # carries through a cut instead of restarting inside every beat.
            out = Image.fromarray(bg.at(self.at(f), fr.w, fr.h))
        else:
            # The flat panel remains the fallback, so a brand that declares no
            # background still renders.
            out = Image.new("RGB", fr.size, br.bg)
        d = ImageDraw.Draw(out)

        n = len(self.items)
        top = fr.h // 2 - (n * 124) // 2
        if self.title:
            d.text((110, top - 104), self.title, font=self.title_font,
                   fill=br.primary)

        t = self.start + f * self.hold
        for i, (text, ok) in enumerate(self.items):
            due = (self.reveals[i] if self.reveals
                   else self.start + self.hold * (i / n) * 0.85)
            if t < due:
                continue
            y = top + i * 124

            # The item's own entrance: it slides up the last few pixels as it
            # arrives, which ties it to the syllable that named it.
            e = _ease_out(min(1.0, (t - due) / self.POP))
            y_in = y + int(round(14 * (1.0 - e)))

            # White for every item, struck or not. Grey-on-dark was measured
            # against the real frame and was not readable on a phone — the
            # strike-through already says "this one does not count", so the ink
            # does not have to say it a second time by being harder to read.
            shadow_text(d, (200, y_in), text, self.font, br.ink)

            # Phase two. Until its verdict is due the item is just an option,
            # with the gutter left empty so the reveal has somewhere to land.
            due_mark = (self.marks[i] if self.marks else due)
            if t < due_mark:
                continue
            m = _ease_out(min(1.0, (t - due_mark) / self.DRAW))
            colour = br.primary if ok else br.negative
            _mark(d, 110, y + 16, 44, ok, colour, progress=m)
            if not ok and self.strike:
                bbox = d.textbbox((200, y), text, font=self.font)
                mid = (bbox[1] + bbox[3]) // 2
                # Drawn from the left, arriving a touch after the cross, so the
                # eye reads mark-then-strike rather than both at once.
                s = _ease_out(min(1.0, (t - due_mark - 0.05) / self.DRAW))
                if s > 0:
                    d.line([(200, mid), (200 + (bbox[2] - 200) * s, mid)],
                           fill=br.strike, width=5)
        return out





# --- watermark -----------------------------------------------------------

def logo_mark(width: int = 300, opacity: int = 255) -> Image.Image | None:
    """The site's wordmark, full opacity, no extra type.

    Unlike the tinnitus mascot this asset already contains the domain, so there
    is nothing to add under it.
    """
    if not LOGO.exists():
        return None
    im = Image.open(LOGO).convert("RGBA")
    im = im.crop(im.getbbox())
    im = im.resize((width, max(1, int(im.height * width / im.width))),
                   Image.LANCZOS)
    if opacity < 255:
        im.putalpha(im.split()[-1].point(lambda v: int(v * opacity / 255)))
    return im


ROAM_MARGIN = 40                # clear air between the mark and the safe edges


def roam_anchors(mark: Image.Image, frame: Frame = VERTICAL,
                 logo_at: tuple[int, int] | None = None,
                 logo_float: float = 8.0) -> list[tuple[int, int]]:
    """Two positions for a roaming watermark: the usual one, and lower right.

    **Why a mark should move at all.** Two reasons, and they are independent.
    A mark that changes position is much harder to crop out of a reposted
    video, which a fixed corner is not. And a static mark in a corner is dead
    weight the eye learns to skip in about two seconds — moving it defeats the
    banner blindness that makes a watermark worthless to the person it is
    supposed to be advertising to.

    **The lower-right anchor is the tight one.** In the vertical frame the
    right rail of platform buttons runs to `safe_right` and the caption block
    starts at `safe_bottom`, so this corner is bounded on both axes where the
    upper-left one is bounded on neither. It is placed against those two edges
    with `ROAM_MARGIN` of air, not against the frame's real corner — a mark in
    the true corner is under the share button on all three platforms.

    Both anchors are returned unvalidated; `render_shots` checks every one of
    them against the safe box and raises rather than shipping a covered mark.
    """
    logo_at = frame.logo_at if logo_at is None else logo_at
    low = (frame.safe_right - ROAM_MARGIN - mark.width,
           int(frame.safe_bottom - ROAM_MARGIN - logo_float - mark.height))
    return [tuple(logo_at), low]


# --- captions ------------------------------------------------------------

CAP_IN, CAP_OUT = 0.13, 0.10    # entrance and exit, in seconds


@dataclass
class CaptionSprite:
    """One caption, cropped to its ink and animated onto the frame.

    Captions used to be burned by ffmpeg as full-frame PNG overlays gated with
    `enable='between(t,..)'`, which is a hard on and a hard off. Against a voice
    that is a real sentence contour, type that snaps on and snaps off is the one
    part of the piece that still reads as generated — the eye catches the
    discontinuity even when the timing is exactly right.

    Compositing here instead costs nothing (every frame is already being drawn
    in Python) and buys a per-frame entrance: the line fades up over `CAP_IN`
    while rising the last few pixels and settling from 94% with a slight
    overshoot. The overshoot is the whole trick — a linear scale-in reads as a
    zoom, a scale-in that passes its mark and comes back reads as something
    being *placed*.

    It also cross-dissolves into the next caption instead of cutting, which is
    what stops a four-caption sentence looking like four separate cards.

    **`fade_in`/`fade_out` are per sprite because karaoke captions need them
    off.** A per-word highlight emits one sprite per word of the same phrase,
    so the entrance would re-fire on every syllable and the phrase would pulse
    and cross-dissolve against a near-identical copy of itself — a soft
    flicker that reads as a broken render. The word frames in the middle of a
    caption set both to zero and hard-cut; only the first frame of a caption
    keeps the entrance and only the last keeps the exit, so the caption as a
    whole still arrives and leaves exactly as it always did.
    """
    img: Image.Image            # cropped to the ink
    at: tuple[int, int]         # where that crop sat in the full frame
    start: float
    end: float
    fade_in: float = CAP_IN
    fade_out: float = CAP_OUT

    def draw(self, frame: Image.Image, t: float) -> None:
        if not (self.start - 0.001 <= t < self.end):
            return
        p = _ease_out((t - self.start) / self.fade_in) if self.fade_in else 1.0
        left = self.end - t
        alpha = (min(p, 1.0 if left > self.fade_out
                     else max(0.0, left / self.fade_out))
                 if self.fade_out else min(p, 1.0))
        if alpha <= 0.004:
            return

        # 0.94 -> 1.0 with a ~1.5% overshoot on the way.
        scale = 0.94 + 0.06 * p + 0.022 * math.sin(math.pi * p)
        rise = 12.0 * (1.0 - p)

        w = max(1, int(round(self.img.width * scale)))
        h = max(1, int(round(self.img.height * scale)))
        im = self.img if (w, h) == self.img.size else \
            self.img.resize((w, h), Image.LANCZOS)
        if alpha < 0.999:
            im = im.copy()
            im.putalpha(im.split()[-1].point(lambda v: int(v * alpha)))

        # Scale about the block's own centre, so the line grows in place rather
        # than out of its top-left corner.
        x = self.at[0] + (self.img.width - w) // 2
        y = self.at[1] + (self.img.height - h) // 2 + int(round(rise))
        frame.alpha_composite(im, (x, y))


def caption_sprite(png: Path, start: float, end: float,
                   fade_in: float = CAP_IN,
                   fade_out: float = CAP_OUT) -> CaptionSprite | None:
    """Crop a rendered caption PNG down to its ink."""
    im = Image.open(png).convert("RGBA")
    box = im.getbbox()
    if box is None:
        return None
    # A couple of pixels of margin, so LANCZOS at 94% has something to sample
    # at the edges instead of hard-cutting the stroke.
    pad = 3
    box = (max(0, box[0] - pad), max(0, box[1] - pad),
           min(im.width, box[2] + pad), min(im.height, box[3] + pad))
    return CaptionSprite(im.crop(box), (box[0], box[1]), start, end,
                         fade_in, fade_out)


# --- assembly ------------------------------------------------------------

def render_shots(out: Path, shots: list[Shot], total: float, fps: int = 30,
                 captions: list[CaptionSprite] | None = None,
                 logo_at: tuple[int, int] | None = None,
                 logo_w: int | None = None,
                 logo_float: float = 8.0, logo_period: float = 6.5,
                 frame: Frame = VERTICAL, transition: str = "dissolve",
                 xfade: float = XFADE,
                 factory=None, mark: "Image.Image | None" = None,
                 brand: Brand = CRYPTO,
                 logo_anchors: "list[tuple[int, int]] | None" = None,
                 logo_hold: float = 13.0,
                 overlays=None, underlays=None) -> Path:
    """Render the picture track: every shot, crossfaded, captions, watermark.

    `logo_at` and `logo_w` default to the frame's own values rather than to the
    vertical ones, because a 300px mark is 27.8% of a 1080-wide frame and 15.6%
    of a 1920-wide one — the same number is a different object in each.

    `factory` builds the prepared object for a drawn shot, given `(shot, frame)`,
    and anything it returns needs only a `draw(f)` method. It defaults to this
    module's own checklist. That indirection is what lets the long-form
    vocabulary — chapter cards, comparisons, stats, quotes — extend this engine
    without it having to know they exist, and without a second copy of the
    crossfade, caption and watermark loop that all of them need.

    `mark` overrides the watermark image, for the sites whose mark is a lockup
    built at render time rather than a file on disk. `brand` is what the
    photographs' hairline and the fallback checklist are drawn in.

    `logo_anchors` makes the mark **roam**: a list of positions it cuts between,
    holding each for `logo_hold` seconds. See `roam_anchors`. Left as None the
    mark stays at `logo_at` and every frame is what it always was.

    `transition` is the default shot-to-shot move. **"dissolve" here is not a
    preference, it is the shipped vertical behaviour** — the shorts are
    byte-reproducible and must stay that way, so long form opts into "push"
    rather than the default changing under them.
    """
    logo_at = frame.logo_at if logo_at is None else logo_at
    logo_w = frame.logo_w if logo_w is None else logo_w

    # The crypto logo is the fallback for a brand whose mark is missing, not
    # for one that has none (`Brand.watermark`, OktAI).
    if mark is None and (brand is None or brand.watermark):
        mark = logo_mark(logo_w)
    # The box the watermark occupies, float included, so a photograph's hairline
    # can dodge it. Resolved from the mark itself rather than assumed: the two
    # sites' marks differ by a factor of four in height at the same width.
    # Only the *first* anchor, deliberately, even when the mark roams. This box
    # exists so a photograph's hairline can dodge the watermark, and the photo
    # layout is built around the upper-left lockup — the band above the picture.
    # Dodging a lower-right anchor as well would push the photograph out of both
    # ends of the frame to avoid a mark that is only there for part of the shot.
    logo_box = (None if mark is None else
                (logo_at[0], int(logo_at[1] - logo_float),
                 mark.width, int(mark.height + 2 * logo_float)))

    # One anchor is the shipped behaviour and stays exactly that: with a single
    # entry the index below is always 0 and `logo_hold` never fires.
    anchors = [tuple(logo_at)] if not logo_anchors else [tuple(a) for a in
                                                         logo_anchors]

    # Insets ride under every other overlay (a title, an opener, the sting)
    # and are timed off the shot's own span, so one cannot outlive its line.
    from ..longform.overlay import InsetOverlay
    insets = [InsetOverlay(s.inset[0], s.start + 0.12, s.start + s.hold,
                           frame=frame, where=s.inset[1],
                           scale=(s.inset[2] if len(s.inset) > 2 else 0.16),
                           brand=brand)
              for s in shots if s is not None and s.inset]

    prepared = []
    for s in shots:
        if s.image is not None:
            prepared.append(PhotoShot(s.image, s.zoom, s.pan, s.aspect, s.bias,
                                      frame=frame, logo_box=logo_box,
                                      brand=brand, name=s.name,
                                      parallax=s.parallax, isolate=s.isolate,
                                      pop=s.pop))
        elif factory is not None:
            prepared.append(factory(s, frame))
        else:
            prepared.append(ChecklistShot(*s.payload, backdrop=s.backdrop,
                                          reveals=s.reveals, marks=s.marks,
                                          start=s.start, hold=s.hold,
                                          frame=frame, brand=brand))

    # `Shot(shader=)` wraps the prepared shot; without it nothing here runs.
    if any(s is not None and getattr(s, "shader", None) for s in shots):
        from ..core.shaderfx import ShaderShot
        prepared = [ShaderShot(p, s.shader, s.hold, brand)
                    if s is not None and getattr(s, "shader", None) else p
                    for p, s in zip(prepared, shots)]

    # `Shot(window=)` puts the prepared shot inside a browser, player or
    # terminal window; without it nothing here runs.
    if any(s is not None and getattr(s, "window", None) for s in shots):
        from ..core.window import WindowShot
        prepared = [WindowShot(p, s.window, s.start, s.hold, frame, brand)
                    if s is not None and getattr(s, "window", None) else p
                    for p, s in zip(prepared, shots)]

    # `Shot(verdict=)` marks the picture wrong or right, over its window too.
    if any(s is not None and getattr(s, "verdict", None) for s in shots):
        from ..core.verdict import VerdictShot
        prepared = [VerdictShot(p, s.verdict, s.start, s.hold, frame,
                                at=s.verdict_at)
                    if s is not None and getattr(s, "verdict", None) else p
                    for p, s in zip(prepared, shots)]

    # `Shot(rec=True)`: the recording dot, over everything the shot draws.
    if any(s is not None and getattr(s, "rec", False) for s in shots):
        from ..core.rec import RecShot
        prepared = [RecShot(p, s.hold, frame)
                    if s is not None and getattr(s, "rec", False) else p
                    for p, s in zip(prepared, shots)]

    if mark is not None:
        if len(anchors) == 1:
            frame.check_top(logo_at[1] - logo_float, f"logo_at={logo_at}")
        else:
            for a in anchors:
                # The float-adjusted box, both ways: the mark travels up as far
                # as it travels down, so the top of the bob is what the top edge
                # has to clear and the bottom of it is what the caption block
                # does.
                frame.check_mark(a[0], a[1] - logo_float, mark.width,
                                 mark.height + 2 * logo_float, f"anchor {a}")

    n = int(round(total * fps)) + fps // 2
    guard.preflight(out)
    proc = subprocess.Popen(
        ["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24",
         "-s", f"{frame.w}x{frame.h}", "-r", str(fps), "-i", "-",
         "-an", "-c:v", "libx264", "-crf", "18", "-preset", "medium",
         "-pix_fmt", "yuv420p", str(out)], stdin=subprocess.PIPE)

    # Checks memory pressure and free disk once a second of output, and kills
    # the encoder and raises before the machine runs out (`core.guard`).
    watch = guard.Watch(out, every=fps, stop=proc.kill)
    released = 0
    for i in range(n):
        watch()
        t = i / fps
        idx = max(0, min(len(shots) - 1,
                         next((k for k, s in enumerate(shots)
                               if t < s.start + s.hold), len(shots) - 1)))
        # A shot the timeline has passed is not drawn again, so one holding
        # decoded footage can let it go (`longform.clip.VideoShot`). Without
        # this every clip's last frames stay resident to the end of the render.
        while released < idx:
            getattr(prepared[released], "release", lambda: None)()
            released += 1
        s = shots[idx]
        f = 0.0 if s.hold <= 0 else min(1.0, max(0.0, (t - s.start) / s.hold))
        pic = prepared[idx].draw(f)

        # Crossfade into the next shot over its final XFADE seconds. Dissolves
        # rather than cuts: the piece is one continuous argument, and a hard cut
        # every five seconds fights the voice instead of following it.
        #
        # `s.xfade` overrides it, and 0.0 cuts. That exists because the rule
        # above is a rule about *photographs*. Dissolving one drawn beat into
        # another cross-fades two sets of type through each other, which does
        # not read as a transition at all — it reads as a rendering fault. Long
        # form sets it to 0 between drawn beats; see `longform/plan.py`.
        xf = xfade if s.xfade is None else s.xfade
        left = s.start + s.hold - t
        if idx + 1 < len(shots) and xf > 0 and 0 < left < xf:
            nxt = shots[idx + 1]
            nf = 0.0 if nxt.hold <= 0 else max(0.0, (t - nxt.start) / nxt.hold)
            incoming = prepared[idx + 1].draw(nf)
            mode = transition if s.transition is None else s.transition
            p = 1.0 - left / xf
            if mode == "dissolve":
                pic = Image.blend(pic, incoming, p)
            else:
                # **A push, not a dissolve.** A cross-dissolve necessarily shows
                # both shots at once, and for a third of a second the outgoing
                # shot's type sits on top of the incoming picture - which is
                # what a viewer reads as a mistake rather than as a transition.
                # Sliding one frame out as the other comes in keeps every pixel
                # showing exactly one shot, and still reads as a deliberate
                # move. Eased at both ends, because a linear slide reads as a
                # scroll rather than a cut.
                #
                # The other moves - whip, glitch, flash, wipe, punch - are
                # chosen per shot by what the cut *means*; see
                # `core/transitions.py`. `push` routes through the same
                # module and is the identical code it always was, so shipped
                # videos render unchanged.
                pic = transitions.apply(mode, pic, incoming, p, frame, brand)

        # Underlays texture the picture itself - under the captions and the
        # watermark, which stay clean (`core.filmfx`).
        for ov in (underlays or ()):
            pic = ov.draw(pic, t)

        pic = pic.convert("RGBA")
        for sprite in (captions or ()):
            sprite.draw(pic, t)

        if mark is not None:
            # **Cut between anchors, never slide.** A lockup travelling across
            # the frame is a second moving object competing with the picture,
            # which is the one thing the viewer is supposed to be following;
            # TikTok's own download watermark cuts for the same reason. The
            # levitation keeps running at each anchor — it is what stops the
            # mark reading as a sticker — and `logo_hold` shares no factor with
            # `logo_period`, so the two never lock into one motion.
            ax, ay = anchors[int(t // logo_hold) % len(anchors)]
            by = ay + logo_float * math.sin(2 * math.pi * t / logo_period)
            iy = math.floor(by)
            pic.alpha_composite(
                mark.transform(mark.size, Image.AFFINE,
                               (1, 0, 0, 0, 1, iy - by), resample=Image.BILINEAR),
                (ax, iy))
        pic = pic.convert("RGB")
        # Overlays go on last, over the watermark: a subscribe sting is
        # the topmost thing in the frame by definition.
        for ov in insets:
            pic = ov.draw(pic, t)
        for ov in (overlays or ()):
            pic = ov.draw(pic, t)

        proc.stdin.write(pic.tobytes())

    proc.stdin.close()
    if proc.wait() != 0:
        raise RuntimeError("ffmpeg failed while encoding the picture track")
    return out
