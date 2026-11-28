"""Beats that span the full frame instead of a column.

A set of cards, a lineup of brand tiles, a numbered track, and a whole
divided into its parts. What they have in common is that the layout needs
the width - a `grid` squeezed into the left column is a list, and a `split`
without room either side is not a division of anything."""

from __future__ import annotations

from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw

from ...core.draw import cover, ease_out, mark, partial, shadow_text, wrap
from .base import RISE, Beat, _display, _font

class Grid(Beat):
    """Items as cards across the whole frame, two or three to a row.

    **This exists because every list looked the same.** `checklist` and
    `compare` both set type in a left column with a ragged right edge, so a
    four-item checklist and a three-a-side comparison read as the same graphic
    at a glance — and across a channel that is the templated sameness the
    strategy doc says gets suppressed. The fix is not a new typeface, it is a
    different *silhouette*: cards on a grid spanning the full width have no
    left column and no ragged edge, and the eye reads them as objects rather
    than as lines of a list.

    So this is the beat for a **set of things** — components, options, formats —
    where a checklist's implied verdict column would be meaningless anyway.
    Nothing here is ticked or struck; if items need verdicts, use `checklist`.

    Each card takes an optional second line, which is where the wide layout
    pays for itself: a checklist has room for a label and nothing else, and
    "8 GB of memory" is a great deal more useful with "enough for any mining
    OS" under it.

    Three to a row from five items up, two below that — a lone card on a
    three-wide final row reads as a mistake, and four in a 2x2 is a better
    shape than 3+1.

    **A card may carry an icon** as a third element, `(label, note, emoji)`.
    This is the skill's long-standing open request ("an emoji beside each
    grid card... rain for rain, a white circle for white noise") and it is
    what makes a set of options readable at a glance instead of read as four
    lines of type. The glyph sits at the card's right edge, vertically
    centred, so the label and note keep their full column and the icon reads
    as the card's marker rather than as a bullet.

    payload: (items, title) where items is [(label, note) | (label, note, emoji), ...]
    """

    EMBLEM = False
    PAD = 30

    def __init__(self, items: list[tuple], title: str = "", done=(), **kw):
        super().__init__(**kw)
        self.items = [tuple(it) + (None,) if len(it) < 3 else tuple(it)
                      for it in items]
        self.title = title
        # **`done`**: indices of cards ticked off - green, a check, as a task
        # done - 0.6 s after the shot opens (2026-11-27, his review: "keep this
        # screen and just mark the PDF card in green as task done").
        self.done = set(done or ())

    def content(self, out: Image.Image, f: float) -> None:
        d = ImageDraw.Draw(out, "RGBA")
        fr = self.frame
        n = len(self.items)
        top0 = self.heading(out, self.title, f)

        usable = fr.w - 2 * self.margin
        # **Three across is a landscape number.** At 1080 wide it is a 293px
        # card, which cannot hold a label and a note at readable size on a
        # phone. Portrait goes one column up to four items and two beyond that,
        # so the cards stay wide and the block grows downward — which is the
        # axis a 9:16 frame actually has to spare.
        #
        # **Three landscape cards go in one column, not 2+1.** A 2x2 grid with
        # its last cell empty reads as a layout that failed to fill rather than
        # as a set of three, and the editor called it exactly that. One column of
        # full-width cards has no hole in it, and at 16:9 a card 1800px wide
        # with a label and a note is a better shape than a 880px one anyway.
        # Four still take the 2x2, which is a complete rectangle.
        if self.portrait:
            cols = 1 if n <= 4 else 2
        else:
            cols = 3 if n >= 5 else (2 if n == 4 else 1)
        rows = (n + cols - 1) // cols
        gap = 36
        cw = (usable - gap * (cols - 1)) // cols

        label_font, note_font = ((_font(54), _font(36)) if self.portrait
                                else (_font(46), _font(31)))
        # An icon eats into the text column, so the wrap width has to know
        # about it before anything is measured — otherwise a label wraps to
        # the full card width and then gets a glyph laid over its last word.
        # **64 in landscape, not 46.** A two-column card at 1920 is ~880px
        # wide, and a 46px glyph in the corner of it read as a smudge rather
        # than as an icon — the point of the icon is to be legible before the
        # label is, which it was not.
        icon_h = (54 if self.portrait else 64) if any(
            e for _, _, e in self.items) else 0
        icon_col = int(icon_h * 1.55) if icon_h else 0
        inner = cw - 2 * self.PAD - icon_col
        # Measure every card first and take one height for all of them. Cards
        # of different heights on a grid read as a broken layout, not as
        # variety, and wrapping is what decides height — the same lesson the
        # other beats learned about centring.
        wrapped = [(wrap(d, lab, label_font, inner),
                    wrap(d, note, note_font, inner) if note else [])
                   for lab, note, _ in self.items]
        lh, nh = (66, 46) if self.portrait else (58, 40)
        ch = max(self.PAD * 2 + len(lw) * lh + (14 + len(nw) * nh if nw else 0)
                 for lw, nw in wrapped)

        block = rows * ch + gap * (rows - 1)
        top = max(top0, (fr.h - block) // 2)

        for i, (lw, nw) in enumerate(wrapped):
            e = self.due(i, n, f)
            if e < 0:
                continue
            r, c = divmod(i, cols)
            x = self.margin + c * (cw + gap)
            y = top + r * (ch + gap) + int(round(RISE * (1.0 - e)))
            a = int(255 * min(1.0, e))

            # A panel rather than an outline alone: on a photographic backdrop
            # an unfilled box lets the blur through and the type loses its
            # ground. 0.55 black is enough to seat it without reading as a
            # second, darker frame.
            k_done = (min(1.0, max(0.0, (self.at(f) - self.start - 0.6) / 0.35))
                      if i in self.done else 0.0)
            ring = tuple(int(self.brand.primary[j] * (1 - k_done)
                             + self.brand.positive[j] * k_done) for j in range(3))
            d.rounded_rectangle([x, y, x + cw, y + ch], radius=14,
                                fill=(0, 0, 0, int(140 * min(1.0, e)))
                                if not k_done else
                                tuple(int(v * 0.30 * k_done) for v in self.brand.positive)
                                + (int(170 * min(1.0, e)),),
                                outline=ring + (a,), width=3 + int(2 * k_done))
            if k_done > 0:
                from ...core.draw import mark as _mark
                s = 38
                # In the icon's place: the tick replaces it.
                _mark(d, x + cw - self.PAD - s - 8, y + (ch - s) // 2, s, True,
                      self.brand.positive, k_done, 7)
            ty = y + self.PAD
            for ln in lw:
                d.text((x + self.PAD, ty), ln, font=label_font,
                       fill=self.brand.ink + (a,))
                ty += lh
            if nw:
                ty += 14
                for ln in nw:
                    d.text((x + self.PAD, ty), ln, font=note_font,
                           fill=self.brand.primary + (int(a * 0.86),))
                    ty += nh

            icon = self.items[i][2]
            if icon and icon_h and not k_done:
                from ...core.vertical import emoji_image
                im = emoji_image(icon, icon_h, getattr(self, "t_now", None))
                if a < 255:
                    im = im.copy()
                    im.putalpha(im.getchannel("A").point(
                        lambda v: v * a // 255))
                # `out` is RGB; hand the glyph's alpha in as the paste mask.
                out.paste(im, (x + cw - self.PAD - im.width,
                               y + (ch - im.height) // 2), im)


class Logos(Beat):
    """Brand tiles for named platforms, revealed one per caption.

    **The narration names companies; the screen should show them.** A script
    that says "Coinbase. Binance. Crypto.com." over a stock photograph of a
    trading desk is asking the viewer to hold three names in their head with no
    help, and the names are the content. The editor's note on the first
    crypto-exchanges cut was exactly this, and it is general: whenever a beat's
    items are *brands*, the brand mark is the strongest possible item art.

    **The site's exchange images are full-bleed brand cards, not transparent
    icons**, and that is what makes this cheap. `public/images/exchanges/` has
    27 of them at ~900x506 — a blue Coinbase card, a yellow Binance card, a
    black Uniswap card. Drawn as rounded tiles they read as a lineup of
    products, which is a silhouette no other beat in the vocabulary has: no
    column of type, no ragged edge, no list.

    They also solve the palette problem rather than causing it. A yellow
    Binance card next to a gold heading would clash if the tile were the
    subject, but at a third of the frame width on a black ground it reads as a
    logo, which is a thing a viewer expects to be its own colour.

    Landscape puts up to four across; portrait stacks them down the frame,
    which is the axis 9:16 has to spare. An optional second element is a short
    label under the tile — "Custodial", "Non-custodial" — for when the lineup
    is making a point rather than just naming names.

    **It can carry verdicts, and it should when the point is a verdict.** A
    third element per item turns the tile into a two-phase beat exactly like
    `checklist`: the tiles arrive as the voice names them, then in the pause a
    tick or a cross draws into each corner. That is what keeps the lineup an
    open question for a few seconds instead of a table — and losing that payoff
    is the one thing that would have made this beat worse than the checklist it
    replaces in the crypto-exchanges short.

    **`numbered`** (2026-11-24, the editor on the OktAI roadmap: "when we
    list the cards add also numbers above the cards for the steps like #1,
    #2"): a gold "#1", "#2"... over each tile, for a lineup that is an order.

    payload: (items, title[, groups[, numbered]]) where items is
    [slug | (slug, label) | (slug, label, ok), ...] and `slug` is either an
    exchange slug resolved under `images/exchanges/` or a path to any image.
    """

    EMBLEM = False
    BADGE = 64                  # the tick/cross drawn into a tile's corner

    # The site's own exchange art. Resolved by slug so a script says
    # `"binance"` rather than carrying a path and an extension it has to keep
    # correct — the extensions are a mix of png, jpg and webp.
    DIR = Path.home() / "Coding/crypto-wiki/public/images/exchanges"

    def __init__(self, items: list, title: str = "",
                 groups: list[tuple[str, int]] | None = None,
                 numbered: bool = False, **kw):
        super().__init__(**kw)
        self.title = title
        self.numbered = bool(numbered)
        # `groups` is [(heading, count), ...] summing to len(items). It puts a
        # centred heading above each run of tiles and forces a single column,
        # which is what a lineup needs the moment the *split* is the point
        # rather than the list: two crosses and two ticks in a 2x2 still leave
        # the viewer inferring what the sides mean.
        if groups and sum(c for _, c in groups) != len(items):
            raise ValueError(
                f"logos groups cover {sum(c for _, c in groups)} items but "
                f"{len(items)} were given")
        self.groups = groups
        norm = []
        for i in items:
            t = (i,) if isinstance(i, (str, Path)) else tuple(i)
            norm.append((t + ("", None))[:3] if len(t) < 3 else t)
        self.items = norm

    @staticmethod
    def _is_badge(im: Image.Image) -> bool:
        """A square image whose corners are transparent: a round badge."""
        if im.mode not in ("RGBA", "LA", "P") or abs(im.width - im.height) > 4:
            return False
        a = im.convert("RGBA").getchannel("A")
        w, h = a.size
        return all(a.getpixel(p) < 16 for p in ((2, 2), (w - 3, 2), (2, h - 3),
                                                  (w - 3, h - 3)))

    def _aspect(self) -> float:
        """The tiles' shape: 1.0 when every non-badge picture is near
        square, else the exchange cards' 16:9."""
        if not hasattr(self, "_shape"):
            ratios = []
            for slug, _, _ in self.items:
                src = self.resolve(slug)
                if src is None:
                    continue
                im = Image.open(src)
                if not self._is_badge(im):
                    ratios.append(im.width / im.height)
            self._shape = (1.0 if ratios and all(0.8 <= r <= 1.25 for r in ratios)
                           else 16 / 9)
        return self._shape

    @classmethod
    def resolve(cls, slug: str | Path) -> Path | None:
        """An exchange slug or a path, as a file that exists."""
        p = Path(slug)
        if p.suffix and p.exists():
            return p
        for ext in (".png", ".jpg", ".jpeg", ".webp"):
            cand = cls.DIR / f"{p.stem}{ext}"
            if cand.exists():
                return cand
        return None

    def content(self, out: Image.Image, f: float) -> None:
        d = ImageDraw.Draw(out, "RGBA")
        fr = self.frame
        n = len(self.items)
        top0 = self.heading(out, self.title, f)

        usable = fr.w - 2 * self.margin
        # Portrait stacks, but four *ungrouped* stacked tiles in 9:16 are 240px
        # tall each and the wordmarks stop being readable at arm's length, so
        # four go 2x2. **Grouped items always take one column**, whatever the
        # count: the group heading is the thing doing the explaining and a
        # heading over a 2x2 has to be read as covering both cells, which is
        # the ambiguity the grouping exists to remove.
        # **Never one tile alone on a row** (2026-11-23, the editor: "when
        # listing socials don't leave just one in a second row - all in one
        # row, or two rows"). Landscape: up to five in one row, more split
        # into two even rows (6 = 3+3, 7 = 4+3).
        def wide(k):
            return k if k <= 5 else -(-k // 2)
        if self.groups:
            cols = 1 if self.portrait else wide(max(c for _, c in self.groups))
        else:
            cols = (1 if n <= 3 else 2) if self.portrait else wide(n)
        gap = 40 if not self.portrait else 30
        tw = (usable - gap * (cols - 1)) // cols
        # One or two badges are not a lineup to fill the frame with: a lone
        # Claude logo came out 600 px tall and soft (the editor, 2026-11-23:
        # "too big and the quality is bad that way").
        if not self.portrait and n <= 2 and not self.groups:
            tw = min(tw, 560)
        # The cards are all near 16:9 and cropping them would cut the wordmark,
        # so the tile takes the card's own shape and the row takes its height.
        # **Square art keeps its shape** (2026-11-26, the ai-audiobooks draft:
        # the 16:9 crop cut the titles off five book covers). When every
        # picture that is not a badge is near square - covers, album art -
        # the tiles are square too.
        aspect = self._aspect()
        th = int(tw / aspect)
        label_font = _font(36 if self.portrait else 38)   # 46 until 2026-11-27
        head_font = _font(54 if self.portrait else 44)
        # A label wider than its tile wraps onto two lines rather than
        # running into the next one ("3 · THE FIRST SECONDS" in a row of
        # five, 2026-11-23).
        lab_lines = [wrap(d, lab.upper(), label_font, tw) if lab else []
                     for _, lab, _ in self.items]
        lab_h = (60 + 44 * (max(len(l) for l in lab_lines) - 1)
                 if any(lab_lines) else 0)
        head_h = 78 if self.groups else 0
        num_font = _font(56 if self.portrait else 48)
        num_h = (70 if self.portrait else 62) if self.numbered else 0

        # One flat plan of what goes down the frame, so the fit and the draw
        # agree by construction: ("head", label, first_item_index) or
        # ("row", [item indices]).
        plan, i = [], 0
        for label, count in (self.groups or [("", n)]):
            if self.groups:
                plan.append(("head", label, i))
            for r in range(0, count, cols):
                plan.append(("row", None, list(range(i + r,
                                                     min(i + r + cols,
                                                         i + count)))))
            i += count

        def measure(t_h):
            cell = num_h + t_h + lab_h
            total = 0
            for k, (kind, _, _) in enumerate(plan):
                total += head_h if kind == "head" else cell
                if k:
                    total += gap
            return total, cell

        block, cell = measure(th)
        # **Width sets the tile size until height cannot take it.** Three
        # labelled tiles stacked in 9:16 come to 1737px against 1920 minus the
        # watermark band, so the last one ran off the bottom — the failure is
        # silent, because nothing in the pipeline knows the beat overflowed.
        # Shrink to fit rather than clip. Group headings are fixed height and
        # come out of the tiles' share, which is why this solves for `th`.
        room = fr.h - top0 - self.margin
        if block > room:
            fixed = sum(head_h for kind, _, _ in plan if kind == "head")
            fixed += gap * (len(plan) - 1) + (lab_h + num_h) * sum(
                1 for kind, _, _ in plan if kind == "row")
            rows = sum(1 for kind, _, _ in plan if kind == "row")
            th = max(60, int((room - fixed) / max(rows, 1)))
            tw = int(th * aspect)
            block, cell = measure(th)

        y = max(top0, (fr.h - block) // 2)
        for k, (kind, label, payload) in enumerate(plan):
            if k:
                y += gap
            if kind == "head":
                # The heading arrives with its own first tile rather than at
                # f=0 — same reasoning as `compare(name_columns=True)`: a label
                # standing over an empty space is a table waiting to be read.
                e = self.due(payload, n, f)
                if e >= 0:
                    d.text((fr.w // 2, y + int(round(RISE * (1.0 - min(1.0, e))))),
                           label.upper(), font=head_font, anchor="ma",
                           fill=self.brand.primary + (int(255 * min(1.0, e)),))
                y += head_h
                continue

            row_w = len(payload) * tw + gap * (len(payload) - 1)
            for c, i in enumerate(payload):
                slug, lab, ok = self.items[i]
                e = self.due(i, n, f)
                if e < 0:
                    continue
                x = (fr.w - row_w) // 2 + c * (tw + gap)
                ty = y + num_h + int(round(RISE * (1.0 - e)))
                a = min(1.0, e)
                if self.numbered:
                    d.text((x + tw // 2, ty - 12), f"#{i + 1}", font=num_font,
                           anchor="md", fill=self.brand.primary + (int(255 * a),))

                # **Raise rather than draw an empty box.** The site has 27
                # exchange cards and the first build of this beat drew a silent
                # empty tile for a name it did not have — the failure mode this
                # repo keeps rediscovering, where the log looks fine and the
                # frame is wrong. A missing logo is a script error, not a
                # render one.
                src = self.resolve(slug)
                if src is None:
                    raise FileNotFoundError(
                        f"no exchange logo for {slug!r} in {self.DIR} — the "
                        f"site has to own the brand card before a beat can "
                        f"show it")
                im = Image.open(src)
                if self._is_badge(im):
                    # **A round badge is shown whole** (2026-11-21, the tool
                    # and platform logos in `tools/oktai_logos.py`): cropping
                    # it to a 16:9 card cut the circle into a lens. Centred in
                    # the tile, as large as the tile is tall, no card frame -
                    # the circle is its own frame.
                    side = th
                    badge = im.convert("RGBA").resize((side, side), Image.LANCZOS)
                    if a < 1.0:
                        badge.putalpha(badge.getchannel("A").point(
                            lambda v: int(v * a)))
                    out.paste(badge, (x + (tw - side) // 2, ty), badge)
                else:
                    tile = cover(im.convert("RGB"), tw, th)
                    if a < 1.0:
                        tile = Image.blend(Image.new("RGB", tile.size,
                                                     self.brand.bg), tile, a)
                    out.paste(tile, (x, ty))
                    d.rounded_rectangle([x, ty, x + tw, ty + th], radius=12,
                                        outline=self.brand.primary + (int(255 * a),),
                                        width=3)
                if lab:
                    for k, ln in enumerate(lab_lines[i]):
                        d.text((x + tw // 2, ty + th + 12 + 44 * k), ln,
                               font=label_font, anchor="ma",
                               fill=self.brand.ink + (int(230 * a),))

                # Phase two: the verdict, drawn into the tile's top-right on a
                # black disc so it reads against a card of any colour — Binance
                # is yellow and Uniswap is black, and a gold tick has to
                # survive both.
                if ok is None:
                    continue
                m = self.marked(i, f)
                if m < 0:
                    continue
                b = self.BADGE
                cx, cy = x + tw - b // 2 - 14, ty + b // 2 + 14
                d.ellipse([cx - b // 2, cy - b // 2, cx + b // 2, cy + b // 2],
                          fill=(0, 0, 0, 210))
                colour = self.brand.primary if ok else self.brand.negative
                mark(d, cx - b // 4, cy - b // 4, b // 2, ok, colour,
                     progress=m)
            y += cell

class Steps(Beat):
    """A numbered sequence along a track. For a procedure, not a set.

    The one thing none of the other beats can show is **order**. A checklist of
    "install the drivers, install the miner, join a pool" is a set of unrelated
    facts; the same three on a track with arrows between them is a procedure,
    and a how-to video is mostly procedures. This is the layout the strategy
    doc listed as `timeline` and never built.

    **Numbers are correct here and wrong on a chapter card**, which is worth
    being explicit about because the chapter card's docstring bans them. A
    numbered agenda tells the viewer they are being lectured. A numbered
    *sequence* is the content — step three genuinely comes after step two, and
    hiding that would be withholding the thing the beat is for.

    The track draws left to right ahead of the nodes, so the shape of the
    sequence is established before any of it has content — the same trick the
    comparison's dividing rule uses, and for the same reason.

    Four or five steps. Six sets the labels too narrow to wrap decently at
    1920; split into two beats before going wider.

    **In portrait the track runs down, not across**, and that is the only
    honest way to do it: five nodes across 1080 is a 216px slot, which cannot
    hold a wrapped label at phone-readable size. Turning the track ninety
    degrees costs nothing and gains everything — a 9:16 frame has height to
    spare and no width at all, and a vertical sequence is if anything the more
    natural reading order. Three or four steps in portrait; five fits but sets
    the labels tight.

    **An item may carry an icon**, written as `(text, emoji)` instead of a
    bare string. The editor's note on the myths cut was that a bare numbered
    track is "a list of words" and wanted something under each item; an emoji
    is the cheapest icon that is already licensed, already colour, and already
    solved — `core.vertical.emoji_image` does the Apple Color Emoji
    bitmap-strike dance and caches, which matters because a beat draws the
    same five glyphs on every one of its ~480 frames.

    The icon replaces the numeral inside the node rather than sitting beside
    the label. Two reasons: a number and an icon both competing inside one
    layout is two systems, and the node is the only element on the track with
    a fixed box to put a square glyph in. **Order is still legible** — the
    track itself is the sequence, which is what it was always for.

    **An icon may be a logo file** (`core.logos.path`, 2026-11-23): the
    OktAI opener's tool chain - each tool on the track in the order it runs,
    the editor's "make it more visual with lines" for a list read as six
    logos in a row. **`base`**, `(logo, text)`, is a band under the whole
    track: the one thing every step runs on - "Claude Code runs every step".

    payload: (steps, title, base) where steps is [text | (text, icon), ...]
    """

    EMBLEM = False
    R = 46                      # node radius

    def __init__(self, steps: list, title: str = "", base: tuple | None = None,
                 numbered: bool = False, **kw):
        super().__init__(**kw)
        # "#1", "#2" over each node (2026-11-27, his review: "add steps
        # numbers above the circles #1, #2"), for nodes that carry icons.
        self.numbered = bool(numbered)
        # Normalise to (text, icon-or-None) so both layouts read one shape.
        self.steps = [(s, None) if isinstance(s, str) else (s[0], s[1])
                      for s in steps]
        self.title = title
        self.base = base
        self._logos: dict = {}

    def _logo(self, path: str, size: int):
        """A logo file fitted inside a node, cached per size."""
        key = (path, size)
        if key not in self._logos:
            im = Image.open(path).convert("RGBA")
            im.thumbnail((size, size), Image.LANCZOS)
            self._logos[key] = im
        return self._logos[key]

    @staticmethod
    def _is_file(icon) -> bool:
        return isinstance(icon, (str, Path)) and str(icon).lower().endswith(
            (".png", ".jpg", ".jpeg", ".webp"))

    def _disc(self, rr: int) -> Image.Image:
        """The node's disc: drawn at 4x and scaled down, so its ring is
        smooth (2026-11-27, his review: "the circles in which the icons are
        are not very sharp, looks low quality"), a glass fill lighter at the
        centre, a gold ring and a soft glow of it. Cached per size."""
        cache = self.__dict__.setdefault("_discs", {})
        if rr in cache:
            return cache[rr]
        from PIL import ImageFilter
        s = 4
        pad = int(rr * 0.45)
        size = (rr + pad) * 2 * s
        c = size / 2
        R = rr * s
        im = Image.new("RGBA", (size, size), (0, 0, 0, 0))
        glow = Image.new("RGBA", (size, size), (0, 0, 0, 0))
        ImageDraw.Draw(glow).ellipse([c - R, c - R, c + R, c + R],
                                     fill=self.brand.primary + (110,))
        glow = glow.filter(ImageFilter.GaussianBlur(pad * s * 0.45))
        im.alpha_composite(glow)
        d = ImageDraw.Draw(im)
        steps = 24
        base = np.array(self.brand.bg, np.float32)
        lit = np.array(self.brand.panel, np.float32) * 1.6
        for k in range(steps):
            r = R * (1 - k / steps)
            col = tuple(int(v) for v in base + (lit - base) * (k / steps) ** 1.5)
            d.ellipse([c - r, c - r, c + r, c + r], fill=col + (255,))
        d.ellipse([c - R, c - R, c + R, c + R], outline=self.brand.primary + (255,),
                  width=int(3.2 * s))
        im = im.resize((size // s, size // s), Image.LANCZOS)
        cache[rr] = im
        return im

    def _node(self, out: Image.Image, d: ImageDraw.ImageDraw, cx: int, cy: int,
              rr: int, i: int, alpha: int, num_font) -> None:
        """The numbered — or iconned — disc on the track."""
        # 16:9 only: in 9:16 the rows sit too close for a number between
        # them (the first Short squeezed "#2" into the track), and the track
        # running down already reads as an order.
        if self.numbered and not self.portrait:
            nf = _font(34)
            d.text((cx, cy - rr - 14), f"#{i + 1}", font=nf, anchor="md",
                   fill=self.brand.primary + (alpha,))
        disc = self._disc(rr)
        if alpha < 255:
            disc = disc.copy()
            disc.putalpha(disc.getchannel("A").point(lambda v: v * alpha // 255))
        out.paste(disc, (cx - disc.width // 2, cy - disc.height // 2), disc)
        icon = self.steps[i][1]
        if icon and self._is_file(icon):
            im = self._logo(str(icon), int(rr * 1.5))
            if alpha < 255:
                im = im.copy()
                im.putalpha(im.getchannel("A").point(
                    lambda v: v * alpha // 255))
            out.paste(im, (cx - im.width // 2, cy - im.height // 2), im)
            return
        if icon:
            from ...core.vertical import emoji_image
            im = emoji_image(icon, int(rr * 1.05), getattr(self, "t_now", None))
            if alpha < 255:
                # Never mutate the cached glyph — fade a copy's alpha instead.
                im = im.copy()
                im.putalpha(im.getchannel("A").point(
                    lambda v: v * alpha // 255))
            # `out` is RGB (the background pass returns RGB), so the emoji's
            # own alpha has to be handed in as the paste mask rather than
            # composited — `alpha_composite` requires an RGBA target.
            out.paste(im, (cx - im.width // 2, cy - im.height // 2), im)
            return
        num = str(i + 1)
        tb = d.textbbox((0, 0), num, font=num_font)
        d.text((cx - (tb[2] - tb[0]) / 2 - tb[0],
                cy - (tb[3] - tb[1]) / 2 - tb[1]),
               num, font=num_font, fill=self.brand.primary + (alpha,))

    def content(self, out: Image.Image, f: float) -> None:
        if self.portrait:
            return self._vertical(out, f)
        return self._horizontal(out, f)

    def _vertical(self, out: Image.Image, f: float) -> None:
        d = ImageDraw.Draw(out, "RGBA")
        fr = self.frame
        n = len(self.steps)
        top0 = self.heading(out, self.title, f)

        rr = int(self.R * 1.25)
        label_font, num_font = _font(52), _font(52)
        lx = self.margin + rr * 2 + 40
        lw = fr.w - lx - self.margin
        wrapped = [wrap(d, t, label_font, lw) for t, _ in self.steps]

        # Rows are as tall as their own label needs, so a two-line step does
        # not force every other node apart.
        line_h, pad = 62, 54
        heights = [max(rr * 2, len(w) * line_h) + pad for w in wrapped]
        block = sum(heights) - pad
        top = max(top0, (fr.h - block) // 2)

        cx = self.margin + rr
        centres = []
        y = top
        for h in heights:
            centres.append(y + max(rr, (h - pad) // 2))
            y += h

        # The track first, drawn downward as the beat opens — the same trick
        # the horizontal version and the comparison's divider use, on the same
        # `open_p` clock so the scaffolding glides at the rate its nodes do.
        e = self.open_p(f, 1.1)
        y0, y1 = centres[0], centres[-1]
        d.line([(cx, y0), (cx, y0 + (y1 - y0) * e)],
               fill=self.brand.primary + (110,), width=3)

        for i, lines in enumerate(wrapped):
            ev = self.due(i, n, f)
            if ev < 0:
                continue
            cy = centres[i]
            a = int(255 * min(1.0, ev))
            self._node(out, d, cx, cy, rr, i, a, num_font)

            ty = cy - (len(lines) * line_h) // 2 + int(round(RISE * (1.0 - ev)))
            for ln in lines:
                shadow_text(d, (lx, ty), ln, label_font,
                            self.brand.ink + (a,), alpha=a)
                ty += line_h

    def _horizontal(self, out: Image.Image, f: float) -> None:
        d = ImageDraw.Draw(out, "RGBA")
        fr = self.frame
        n = len(self.steps)
        top0 = self.heading(out, self.title, f)

        usable = fr.w - 2 * self.margin
        slot = usable / n
        label_font, num_font = _font(38), _font(42)
        lw = int(slot - 46)
        wrapped = [wrap(d, s, label_font, lw) for s, _ in self.steps]
        logos = any(self._is_file(ic) for _, ic in self.steps)
        icons = any(ic for _, ic in self.steps)
        rr = int(self.R * 1.35) if (logos or icons) else self.R

        base_h = 120 if self.base else 0
        block = rr * 2 + 40 + max(len(w) for w in wrapped) * 48 + (
            base_h + 70 if self.base else 0)
        top = max(top0, (fr.h - block) // 2)
        cy = top + rr

        # The track first, drawn across as the beat opens, on `open_p` so it
        # glides at the same rate as the nodes that populate it.
        e = self.open_p(f, 1.1)
        x0 = self.margin + slot / 2
        x1 = self.margin + usable - slot / 2
        d.line([(x0, cy), (x0 + (x1 - x0) * e, cy)],
               fill=self.brand.primary + (110,), width=3)

        for i, lines in enumerate(wrapped):
            ev = self.due(i, n, f)
            if ev < 0:
                continue
            cx = self.margin + slot * (i + 0.5)
            a = int(255 * min(1.0, ev))

            # The node is filled with the page ground, not left transparent —
            # the track runs behind it and a line crossing a numeral is the
            # kind of two-graphics-at-once fault the transitions doc warns
            # about.
            self._node(out, d, int(cx), int(cy), rr, i, a, num_font)

            ty = cy + rr + 40 + int(round(RISE * (1.0 - ev)))
            for ln in lines:
                tb = d.textbbox((0, 0), ln, font=label_font)
                shadow_text(d, (cx - (tb[2] - tb[0]) / 2 - tb[0], ty),
                            ln, label_font, self.brand.ink + (a,), alpha=a)
                ty += 48

        if self.base:
            by = cy + rr + 40 + max(len(w) for w in wrapped) * 48 + 60
            self._base(out, d, x0 - rr, x1 + rr, by, base_h, e)

    def _base(self, out: Image.Image, d: ImageDraw.ImageDraw, x0: float,
              x1: float, y: int, h: int, e: float) -> None:
        """The band under the track: what every step runs on. It draws out
        from the centre with the track, so it reads as the floor the steps
        stand on, there before any of them."""
        logo, text = self.base
        a = int(255 * min(1.0, e * 1.4))
        if a <= 0:
            return
        cx, half = (x0 + x1) / 2, (x1 - x0) / 2 * min(1.0, e * 1.2)
        d.rounded_rectangle([cx - half, y, cx + half, y + h], radius=h // 2,
                            fill=self.brand.panel + (int(235 * a / 255),),
                            outline=self.brand.primary + (a,), width=3)
        font = _font(46)
        im = self._logo(str(logo), int(h * 0.62)) if logo else None
        tw = d.textlength(text, font=font)
        gap = 22 if im else 0
        w = tw + (im.width + gap if im else 0)
        x = cx - w / 2
        if im and e > 0.5:
            out.paste(im, (int(x), int(y + (h - im.height) / 2)), im)
            x += im.width + gap
        if e > 0.5:
            tb = d.textbbox((0, 0), text, font=font)
            d.text((x, y + (h - (tb[3] - tb[1])) / 2 - tb[1]), text, font=font,
                   fill=self.brand.ink + (a,))


class Split(Beat):
    """One whole thing, divided into many equal claims on it.

    **Built for real-world asset tokenization (2026-09-18), because the library
    could not draw its central noun.** "A twelve-million-dollar building split
    into a hundred and twenty thousand tokens" is a *division*, and nothing
    else here shows one: `bars` shows proportions of a whole but never the
    whole being cut, `grid` is a set of different things, and a stock clip of
    a tower says "building" and nothing about who owns it. Reusable for any
    fractional claim - shares of a fund, a supply divided among holders, a
    royalty stream split by stake.

    Two reveals, in this order:

    0. **The whole.** A block outline draws round its perimeter against the
       voice and fills dimly, with its name and value inside. "One building,
       worth twelve million dollars."
    1. **The split.** Grid lines draw across the block, then every cell lights
       a small coin in a diagonal wave, and the part's label sets under it.
       "Split into a hundred and twenty thousand tokens, a hundred dollars
       each."

    **The cell count is a picture, not the figure.** 160 cells stand in for
    120,000; the real numbers are in the labels. Drawing the true count would
    be a grey haze, which is the opposite of "many equal pieces".

    Vector layer supersampled like `Dial` - the coins are small circles and
    PIL does not antialias them.

    payload: (whole, whole_note, part, part_note, title)
    """

    EMBLEM = False
    SS = 2

    def __init__(self, whole: str, whole_note: str = "", part: str = "",
                 part_note: str = "", title: str = "", **kw):
        super().__init__(**kw)
        self.whole, self.whole_note = whole, whole_note
        self.part, self.part_note = part, part_note
        self.title = title

        # **Raise on a name too wide for the frame**, the same guard `Bars`
        # carries for an over-long value. `whole` and `part` are set in the
        # display face at 80px (portrait) / 72px and are drawn *centred with
        # no wrap and no fit*, so an over-long one runs off both edges of the
        # frame - unclipped, unraised and invisible until the render is
        # looked at. "MILLIONS OF CUSTOMERS" measures 1176px against a 1080px
        # portrait frame and shipped into a cut that way (crypto-whale,
        # 2026-09-24); the shipped payloads that work are 14-15 characters.
        # Checked here rather than at draw time so the script fails in a
        # second instead of twelve minutes into a render.
        from PIL import Image as _Im, ImageDraw as _Dr
        d = _Dr.Draw(_Im.new("RGB", (10, 10)))
        for label, name in ((self.whole, "whole"), (self.part, "part")):
            if not label:
                continue
            f = _display(80 if self.frame.h > self.frame.w else 72)
            w = d.textlength(label, font=f)
            if w > self.frame.w - 2 * 40:
                raise ValueError(
                    f"split {name}={label!r} is {w:.0f}px wide and the frame "
                    f"is {self.frame.w}px - it will draw off both edges. "
                    f"Shorten it to about 15 characters.")

    def _geom(self) -> tuple[int, int, int, int, int, int]:
        """x, y, w, h of the block, and its cols, rows."""
        fr = self.frame
        if self.portrait:
            w, h = 860, 860
            return (fr.w - w) // 2, 560, w, h, 11, 11
        w, h = 1080, 450
        return (fr.w - w) // 2, 400, w, h, 20, 8

    def content(self, out: Image.Image, f: float) -> None:
        d = ImageDraw.Draw(out, "RGBA")
        self.heading(out, self.title, f)
        x, y, w, h, cols, rows = self._geom()
        prim = self.brand.primary

        e0 = self.due(0, 2, f)
        if e0 < 0:
            return
        outline = self.span_p(0, f, lead=0.05, cap=1.4)
        e1 = self.due(1, 2, f)
        lines = self.span_p(1, f, lead=0.05, cap=1.2) if e1 >= 0 else 0.0
        # The coin wave starts as the grid finishes and runs its own clock:
        # it is a consequence of the split, not a thing the voice names.
        wave = 0.0
        if e1 >= 0 and self.reveals and len(self.reveals) > 1:
            wave = max(0.0, (self.at(f) - self.reveals[1] - 0.9) / 1.3)

        S = self.SS
        layer = Image.new("RGBA", ((w + 20) * S, (h + 20) * S), (0, 0, 0, 0))
        v = ImageDraw.Draw(layer)
        o = 10 * S
        W, H = w * S, h * S

        # The fill arrives with the outline, dim, so the whole reads as one
        # object before it is cut.
        v.rectangle([o, o, o + W, o + H],
                    fill=prim + (int(38 * min(1.0, outline * 1.4)),))
        # Perimeter, drawn as one travelling line from the top-left corner.
        per = [(o, o), (o + W, o), (o + W, o + H), (o, o + H), (o, o)]
        partial(v, per, outline, prim + (255,), 5 * S)

        if lines > 0:
            # Verticals sweep down, horizontals sweep across, both on one clock.
            for c in range(1, cols):
                cx = o + W * c / cols
                v.line([(cx, o), (cx, o + H * lines)],
                       fill=prim + (150,), width=2 * S)
            for r in range(1, rows):
                cy = o + H * r / rows
                v.line([(o, cy), (o + W * lines, cy)],
                       fill=prim + (150,), width=2 * S)

        if wave > 0:
            cw, ch = W / cols, H / rows
            rad = min(cw, ch) * 0.28
            span = cols + rows - 2
            for r in range(rows):
                for c in range(cols):
                    k = min(1.0, max(0.0, wave * 1.6 - 0.6 * (c + r) / span))
                    if k <= 0:
                        continue
                    cx, cy = o + cw * (c + 0.5), o + ch * (r + 0.5)
                    rr = rad * (0.6 + 0.4 * ease_out(k))
                    v.ellipse([cx - rr, cy - rr, cx + rr, cy + rr],
                              fill=prim + (int(230 * k),))

        layer = layer.resize((w + 20, h + 20), Image.LANCZOS)
        out.paste(layer, (x - 10, y - 10), layer)

        # --- type -----------------------------------------------------------
        # The whole's name sits centred inside the block until the coins
        # reach the middle, then leaves - the object has become its parts.
        name_f = _display(96 if self.portrait else 88)
        note_f = _font(48 if self.portrait else 44)
        fade = 1.0 - min(1.0, wave * 1.8)
        a = int(255 * min(1.0, e0) * fade)
        if a > 0:
            bb = d.textbbox((0, 0), self.whole, font=name_f)
            tw, th = bb[2] - bb[0], bb[3] - bb[1]
            nb = d.textbbox((0, 0), self.whole_note, font=note_f)
            block = th + (28 + nb[3] - nb[1] if self.whole_note else 0)
            ty = y + (h - block) // 2 - bb[1]
            shadow_text(d, (x + (w - tw) // 2, ty), self.whole, name_f,
                        self.brand.ink + (a,), alpha=a)
            if self.whole_note:
                shadow_text(d, (x + (w - (nb[2] - nb[0])) // 2,
                                ty + bb[3] + 28 - nb[1]),
                            self.whole_note, note_f, prim + (a,), alpha=a)

        # After the wave, the whole's name moves above the block in small
        # type so the figure it was worth stays on screen beside the parts.
        if wave > 0.4 and self.whole_note:
            k = min(1.0, (wave - 0.4) * 2.0)
            small = f"{self.whole}  ·  {self.whole_note}"
            sb = d.textbbox((0, 0), small, font=note_f)
            shadow_text(d, (x + (w - (sb[2] - sb[0])) // 2,
                            y - 36 - (sb[3] - sb[1]) + int(RISE * (1 - k))),
                        small, note_f, self.brand.ink + (int(220 * k),),
                        alpha=int(255 * k))

        if wave > 0.5 and self.part:
            k = min(1.0, (wave - 0.5) * 2.0)
            part_f = _display(80 if self.portrait else 72)
            pb = d.textbbox((0, 0), self.part, font=part_f)
            py = y + h + 40 + int(RISE * (1 - k))
            shadow_text(d, (x + (w - (pb[2] - pb[0])) // 2, py - pb[1]),
                        self.part, part_f, prim + (int(255 * k),),
                        alpha=int(255 * k))
            if self.part_note:
                qb = d.textbbox((0, 0), self.part_note, font=note_f)
                shadow_text(d, (x + (w - (qb[2] - qb[0])) // 2,
                                py + (pb[3] - pb[1]) + 22 - qb[1]),
                            self.part_note, note_f,
                            self.brand.ink + (int(230 * k),),
                            alpha=int(255 * k))




class Replicate(Beat):
    """One job, done again by every computer in a network.

    **Built for `decentralized-ai-can-ai-run-on-the-blockchain` (2026-10-16),
    because the library could not draw the noun every blockchain topic rests
    on.** "Every computer in the network repeats every step and checks the
    others" is *replication*, and nothing here shows it: `split` cuts one
    whole into parts (the opposite claim), `grid` is a set of different
    things, and a server room says "data centre" and nothing about copies.
    Reusable for consensus, for "every node checks every transaction", for
    every miner hashing the same block.

    Two reveals, in this order:

    0. **The job.** A card draws round its edge against the voice, its name
       and note set inside, and a progress bar along its foot fills once -
       one computer doing the work.
    1. **The copies.** A stem drops from the card, a grid of node tiles
       lights in a wave outward from under it, and then **every tile's bar
       fills in lockstep** - the same work, at the same moment, everywhere.
       The lockstep is the whole argument: tiles that each filled on their
       own clock would read as a network sharing the job out, which is what
       a blockchain does *not* do. The copies' label sets under the grid.

    **The tile count is a picture, not the figure** - 48 tiles stand in for
    thousands, exactly as `split`'s 160 cells stand in for 120,000. The real
    number lives in `copies`.

    payload: (job, job_note, copies, copies_note, title)
    """

    EMBLEM = False
    SS = 2

    def __init__(self, job: str, job_note: str = "", copies: str = "",
                 copies_note: str = "", title: str = "", **kw):
        super().__init__(**kw)
        self.job, self.job_note = job, job_note
        self.copies, self.copies_note = copies, copies_note
        self.title = title
        # Same guard as `Split`: the names are display-face, centred, unwrapped.
        from PIL import Image as _Im, ImageDraw as _Dr
        d = _Dr.Draw(_Im.new("RGB", (10, 10)))
        card_w = self._geom()[0][2]
        for label, name, size, room in (
                (self.job, "job", self._job_size(), card_w - 60),
                (self.copies, "copies", self._copies_size(), self.frame.w - 80)):
            if label:
                w = d.textlength(label, font=_display(size))
                if w > room:
                    raise ValueError(
                        f"replicate {name}={label!r} is {w:.0f}px wide and has "
                        f"{room}px - it will draw off the card. Shorten it.")

    def _job_size(self) -> int:
        return 64 if self.portrait else 60

    def _copies_size(self) -> int:
        return 72 if self.portrait else 64

    def _geom(self) -> tuple:
        """card (x, y, w, h), grid (x, y, w, h), cols, rows."""
        fr = self.frame
        if self.portrait:
            cw, ch = 860, 230
            cx, cy = (fr.w - cw) // 2, 470
            gw, gh = 860, 620
            return (cx, cy, cw, ch), ((fr.w - gw) // 2, 860, gw, gh), 6, 8
        cw, ch = 820, 190
        cx, cy = (fr.w - cw) // 2, 300
        gw, gh = 1320, 300
        return (cx, cy, cw, ch), ((fr.w - gw) // 2, 600, gw, gh), 12, 4

    @staticmethod
    def _bar(v: ImageDraw.ImageDraw, x: float, y: float, w: float, h: float,
             p: float, prim: tuple, a: int) -> None:
        v.rounded_rectangle([x, y, x + w, y + h], radius=h / 2,
                            fill=prim + (int(a * 0.22),))
        if p > 0:
            v.rounded_rectangle([x, y, x + max(h, w * p), y + h], radius=h / 2,
                                fill=prim + (a,))

    def content(self, out: Image.Image, f: float) -> None:
        d = ImageDraw.Draw(out, "RGBA")
        self.heading(out, self.title, f)
        (cx, cy, cw, ch), (gx, gy, gw, gh), cols, rows = self._geom()
        prim = self.brand.primary
        t = self.at(f)
        rv = self.reveals or [self.start, self.start + self.hold * 0.45]

        e0 = self.due(0, 2, f)
        if e0 < 0:
            return
        outline = self.span_p(0, f, lead=0.05, cap=1.0)
        # The one computer's bar fills on its own clock, after the card is up.
        p0 = _ease_io((t - rv[0] - 0.5) / 1.4)

        e1 = self.due(1, 2, f)
        stem = self.span_p(1, f, lead=0.05, cap=0.45) if e1 >= 0 else 0.0
        wave = max(0.0, (t - rv[1] - 0.35) / 1.0) if e1 >= 0 else 0.0
        # Every copy's bar runs one clock - the lockstep is the point.
        p1 = _ease_io((t - rv[1] - 1.45) / 1.4) if e1 >= 0 else 0.0

        S = self.SS
        pad = 12
        X0, Y0 = min(cx, gx) - pad, cy - pad
        X1, Y1 = max(cx + cw, gx + gw) + pad, gy + gh + pad
        layer = Image.new("RGBA", ((X1 - X0) * S, (Y1 - Y0) * S), (0, 0, 0, 0))
        v = ImageDraw.Draw(layer)

        def L(x, y):
            return ((x - X0) * S, (y - Y0) * S)

        # --- the job card ---------------------------------------------------
        a0, b0 = L(cx, cy), L(cx + cw, cy + ch)
        v.rectangle([a0, b0], fill=prim + (int(34 * min(1.0, outline * 1.4)),))
        per = [a0, (b0[0], a0[1]), b0, (a0[0], b0[1]), a0]
        partial(v, per, outline, prim + (255,), 5 * S)
        bx, by = L(cx + 46, cy + ch - 46)
        self._bar(v, bx, by, (cw - 92) * S, 14 * S, p0, prim,
                  int(255 * min(1.0, max(0.0, e0))))

        # --- the stem, then the copies ---------------------------------------
        if stem > 0:
            sx = cx + cw / 2
            v.line([L(sx, cy + ch), L(sx, cy + ch + (gy - 26 - cy - ch) * stem)],
                   fill=prim + (200,), width=4 * S)
        tw = (gw - (cols - 1) * 18) / cols
        th = (gh - (rows - 1) * 18) / rows
        if wave > 0:
            # Outward from the tile under the stem, so the copies read as
            # coming *from* the job rather than being laid out beside it.
            mx, my = (cols - 1) / 2, 0.0
            far = ((cols / 2) ** 2 + rows ** 2) ** 0.5
            for r in range(rows):
                for c in range(cols):
                    dist = ((c - mx) ** 2 + (r - my) ** 2) ** 0.5 / far
                    k = min(1.0, max(0.0, (wave - 0.75 * dist) / 0.25))
                    if k <= 0:
                        continue
                    x = gx + c * (tw + 18)
                    y = gy + r * (th + 18) + RISE * (1 - ease_out(k)) * 0.6
                    a = int(255 * k)
                    v.rounded_rectangle([L(x, y), L(x + tw, y + th)],
                                        radius=10 * S,
                                        fill=prim + (int(30 * k),),
                                        outline=prim + (int(a * 0.85),),
                                        width=3 * S)
                    bh = max(6, th * 0.16)
                    bxx, byy = L(x + tw * 0.16, y + th - bh - th * 0.22)
                    self._bar(v, bxx, byy, tw * 0.68 * S, bh * S, p1, prim, a)

        layer = layer.resize((X1 - X0, Y1 - Y0), Image.LANCZOS)
        out.paste(layer, (X0, Y0), layer)

        # --- type -------------------------------------------------------------
        a = int(255 * min(1.0, max(0.0, e0)))
        name_f = _display(self._job_size())
        note_f = _font(44 if self.portrait else 40)
        nb = d.textbbox((0, 0), self.job, font=name_f)
        qb = d.textbbox((0, 0), self.job_note, font=note_f) if self.job_note else None
        block = (nb[3] - nb[1]) + ((qb[3] - qb[1]) + 18 if qb else 0)
        top = cy + (ch - 46 - block) // 2 + 6
        shadow_text(d, (cx + (cw - (nb[2] - nb[0])) // 2, top - nb[1]),
                    self.job, name_f, self.brand.ink + (a,), alpha=a)
        if qb:
            shadow_text(d, (cx + (cw - (qb[2] - qb[0])) // 2,
                            top + (nb[3] - nb[1]) + 18 - qb[1]),
                        self.job_note, note_f, prim + (a,), alpha=a)

        if wave > 0.8 and self.copies:
            k = min(1.0, (wave - 0.8) * 2.5)
            ak = int(255 * k)
            cf = _display(self._copies_size())
            pb = d.textbbox((0, 0), self.copies, font=cf)
            py = gy + gh + (44 if self.portrait else 34) + int(RISE * (1 - k))
            shadow_text(d, ((self.frame.w - (pb[2] - pb[0])) // 2, py - pb[1]),
                        self.copies, cf, prim + (ak,), alpha=ak)
            if self.copies_note:
                rb = d.textbbox((0, 0), self.copies_note, font=note_f)
                shadow_text(d, ((self.frame.w - (rb[2] - rb[0])) // 2,
                                py + (pb[3] - pb[1]) + 20 - rb[1]),
                            self.copies_note, note_f,
                            self.brand.ink + (int(230 * k),), alpha=ak)


def _ease_io(p: float) -> float:
    p = min(1.0, max(0.0, p))
    return p * p * (3.0 - 2.0 * p)


class Pool(Beat):
    """A trading pool - the coin on one side, the buyers' money on the
    other - and the money side being pulled out.

    **Built for `what-are-memecoins` (2026-10-22), because the library could
    not draw the noun a rug pull rests on.** A meme coin is bought and sold
    against a pool, not a person, and a rug pull is the creator taking the
    money half of it away. Narrated over a stock clip of cash, that is "money
    went somewhere"; drawn, it is the mechanism: the coins are still there and
    there is nothing left on the other side to sell them into. `split` cuts a
    whole into parts and `bars` compares sizes - neither shows one side of a
    pair emptying while the other stays full. Reusable for any liquidity
    pool, a DEX swap, or a bank run.

    Three reveals, in this order:

    0. **The coin side.** The left tank draws round, and coin discs stack up
       from its floor, row by row.
    1. **The money side.** The right tank draws round and fills with a liquid
       whose surface moves - money, not tokens, so a different material.
    2. **The pull.** A pipe opens under the money side, the level drains down
       it to `pulled` at its foot, and the coins left behind go grey;
       `pulled_note` sets under them in the negative colour once the money
       has gone.

    payload: (coin, coin_note, money, money_note, pulled, pulled_note, title)
    """

    EMBLEM = False
    SS = 2
    LEVEL = 0.72                # how full both sides start

    def __init__(self, coin: str, coin_note: str = "", money: str = "",
                 money_note: str = "", pulled: str = "",
                 pulled_note: str = "", title: str = "", **kw):
        super().__init__(**kw)
        self.coin, self.coin_note = coin, coin_note
        self.money, self.money_note = money, money_note
        self.pulled, self.pulled_note = pulled, pulled_note
        self.title = title
        # Display-face names, centred over a tank and unwrapped - same guard
        # as `Split` and `Replicate`, so an over-long name fails here rather
        # than twelve minutes into a render.
        d = ImageDraw.Draw(Image.new("RGB", (10, 10)))
        (_, _, tw, _), _, _ = self._geom()
        for label, name in ((coin, "coin"), (money, "money")):
            w = d.textlength(label, font=_display(self._name_size()))
            if w > tw:
                raise ValueError(f"pool {name}={label!r} is {w:.0f}px wide and "
                                 f"its tank is {tw}px. Shorten it.")
        for label, name, size in ((coin_note, "coin_note", self._note_size()),
                                  (money_note, "money_note", self._note_size()),
                                  (pulled_note, "pulled_note", self._note_size()),
                                  (pulled, "pulled", self._name_size())):
            w = d.textlength(label, font=(_display(size) if name == "pulled"
                                          else _font(size)))
            if w > tw + 40:
                raise ValueError(f"pool {name}={label!r} is {w:.0f}px wide and "
                                 f"has {tw + 40}px under its tank. Shorten it.")

    def _name_size(self) -> int:
        return 58 if self.portrait else 54

    def _note_size(self) -> int:
        return 40 if self.portrait else 36

    def _geom(self) -> tuple:
        """left tank (x, y, w, h), right tank (x, y, w, h), names y."""
        fr = self.frame
        if self.portrait:
            tw, th, gap = 440, 620, 32
            ty = 740
            names = 540
        else:
            tw, th, gap = 540, 350, 48
            ty = 450
            names = self.head_y + 110
        x0 = (fr.w - (2 * tw + gap)) // 2
        return (x0, ty, tw, th), (x0 + tw + gap, ty, tw, th), names

    def content(self, out: Image.Image, f: float) -> None:
        import math
        d = ImageDraw.Draw(out, "RGBA")
        self.heading(out, self.title, f)
        (lx, ly, tw, th), (rx, ry, _, _), names_y = self._geom()
        prim = self.brand.primary
        ink = self.brand.ink
        neg = self.brand.negative
        t = self.at(f)
        rv = self.reveals or [self.start + self.hold * k for k in (0.0, 0.3, 0.6)]

        e0 = self.due(0, 3, f)
        if e0 < 0:
            return
        e1, e2 = self.due(1, 3, f), self.due(2, 3, f)
        o0 = self.span_p(0, f, lead=0.05, cap=0.9)
        o1 = self.span_p(1, f, lead=0.05, cap=0.9) if e1 >= 0 else 0.0
        # The fills follow their outlines on their own short clocks.
        c_fill = _ease_io((t - rv[0] - 0.35) / 1.3)
        m_fill = _ease_io((t - rv[1] - 0.35) / 1.3) if e1 >= 0 else 0.0
        drain = _ease_io((t - rv[2] - 0.30) / 1.7) if e2 >= 0 else 0.0
        pipe = _ease_io((t - rv[2] - 0.05) / 0.35) if e2 >= 0 else 0.0

        S = self.SS
        pad = 16
        foot = ly + th + (230 if self.portrait else 170)
        X0, Y0 = lx - pad, ly - pad
        X1, Y1 = rx + tw + pad, foot
        layer = Image.new("RGBA", ((X1 - X0) * S, (Y1 - Y0) * S), (0, 0, 0, 0))
        v = ImageDraw.Draw(layer)

        def L(x, y):
            return ((x - X0) * S, (y - Y0) * S)

        def tank(x, y, p, a):
            # Open at the top: down the left wall, along the floor, up the right.
            v.rectangle([L(x, y), L(x + tw, y + th)], fill=(255, 255, 255, int(10 * p)))
            partial(v, [L(x, y), L(x, y + th), L(x + tw, y + th), L(x + tw, y)],
                    p, prim + (a,), 5 * S)

        # --- the coin side: discs stacked row by row ---------------------------
        tank(lx, ly, o0, 255)
        r = 21 if self.portrait else 19
        step = 2 * r + 7
        cols = int((tw - 24) // step)
        rows = int((th * self.LEVEL) // (step * 0.82))
        ox = lx + (tw - cols * step) / 2 + step / 2
        grey = (118, 118, 118)
        for row in range(rows):
            k = min(1.0, max(0.0, c_fill * rows - row))
            if k <= 0:
                break
            cy = ly + th - 14 - r - row * step * 0.82 + (1 - ease_out(k)) * -18
            shift = step / 2 if row % 2 else 0
            for c in range(cols - (1 if row % 2 else 0)):
                cx = ox + c * step + shift
                col = tuple(int(prim[i] + (grey[i] - prim[i]) * drain) for i in range(3))
                a = int(255 * k)
                v.ellipse([L(cx - r, cy - r), L(cx + r, cy + r)], fill=col + (a,))
                v.ellipse([L(cx - r + 6, cy - r + 6), L(cx + r - 6, cy + r - 6)],
                          outline=(23, 23, 23, int(a * 0.55)), width=2 * S)

        # --- the money side: a liquid with a moving surface --------------------
        if e1 >= 0:
            tank(rx, ry, o1, 255)
            level = self.LEVEL * m_fill * (1.0 - drain)
            if level > 0.004:
                top = ry + th - th * level
                pts = [L(rx + 5, ry + th - 3)]
                for i in range(41):
                    x = rx + 5 + (tw - 10) * i / 40
                    wave = math.sin(i / 40 * math.tau * 1.5 + t * 2.6) * 6 * min(1.0, level * 6)
                    pts.append(L(x, top + wave))
                pts.append(L(rx + tw - 5, ry + th - 3))
                v.polygon(pts, fill=ink + (205,))
            # The pipe under the money side, and the stream running down it.
            # The pipe under the money side - an open channel that grows down
            # to the label - and the stream running down it.
            if pipe > 0:
                px = rx + tw / 2
                pw = 30
                end = foot - 74
                bot = ry + th + (end - ry - th) * pipe
                v.rectangle([L(px - pw / 2, ry + th - 3), L(px + pw / 2, bot)],
                            outline=prim + (255,), width=4 * S)
                if 0 < drain < 1:
                    sw = (pw - 12) * min(1.0, (1 - drain) * 4)
                    v.rectangle([L(px - sw / 2, ry + th - 3),
                                 L(px + sw / 2, ry + th + (end - ry - th) * min(1.0, drain * 5))],
                                fill=ink + (205,))
                if pipe >= 1:
                    self._head(v, L(px, end - 10), L(px, end + 14), prim + (255,), s=18 * S)

        layer = layer.resize((X1 - X0, Y1 - Y0), Image.LANCZOS)
        out.paste(layer, (X0, Y0), layer)

        # --- type ----------------------------------------------------------------
        name_f, note_f = _display(self._name_size()), _font(self._note_size())

        def centred(text, font, cx, y, fill, a):
            b = d.textbbox((0, 0), text, font=font)
            shadow_text(d, (cx - (b[2] - b[0]) / 2 - b[0], y - b[1]), text, font,
                        fill + (a,), alpha=a)
            return b[3] - b[1]

        for x, e, name, note in ((lx, e0, self.coin, self.coin_note),
                                 (rx, e1, self.money, self.money_note)):
            if e < 0:
                continue
            a = int(255 * min(1.0, e))
            y = names_y + int(RISE * (1 - e))
            h = centred(name, name_f, x + tw / 2, y, prim, a)
            if note:
                centred(note, note_f, x + tw / 2, y + h + 16, ink, a)

        if self.pulled and drain > 0.25:
            k = min(1.0, (drain - 0.25) * 3)
            centred(self.pulled, name_f, rx + tw / 2, foot - 44 + int(RISE * (1 - k)),
                    prim, int(255 * k))
        if self.pulled_note and drain > 0.8:
            k = min(1.0, (drain - 0.8) * 5)
            centred(self.pulled_note, note_f, lx + tw / 2,
                    ly + th + 28 + int(RISE * (1 - k)), neg, int(255 * k))
