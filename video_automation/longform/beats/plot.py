"""Beats that draw a curve or a series against an axis.

Time, trajectory and frequency. All three draw *onto* an axis that is
established first, and all three travel while the sentence that describes
them is being spoken - a plot that is simply present when the shot cuts in
reads as a screenshot."""

from __future__ import annotations

import math

from PIL import Image, ImageDraw

from ...core.draw import ease_out, partial, wrap
from .base import Beat, _font


def _dense(pts: list, step: float = 6.0) -> list:
    """Points every `step` px along a polyline, so a box test cannot slip
    between two vertices that sit either side of it."""
    out = []
    for (ax, ay), (bx, by) in zip(pts, pts[1:]):
        n = max(1, int(math.hypot(bx - ax, by - ay) / step))
        out += [(ax + (bx - ax) * k / n, ay + (by - ay) * k / n) for k in range(n)]
    return out + pts[-1:]

GAIN = (74, 200, 120)
LOSS = (235, 64, 52)

class Timeline(Beat):
    """Dated events along a horizontal axis, **spaced by their real dates**.

    This is the difference between this and `steps`, and it is the whole
    reason the beat exists: `steps` puts four nodes at equal intervals because
    a procedure has no duration between its steps. A history does. "2009,
    2017, 2021, 2024" on an even track tells the viewer those gaps were the
    same size, which on the two subjects this channel covers is actively
    false - crypto's interesting years are clustered and tinnitus research
    has decade-long silences in it.

    So positions come from the numbers. The axis spans the first and last
    date, every other node lands where it actually falls, and a cluster looks
    like a cluster. A label collides with its neighbour when two dates are
    close, which is why labels alternate above and below the axis.

    payload: (events, title) where events is [(date, text), ...]

    `date` is whatever the script says out loud - "2009", "March 2020", "1st
    century". It is parsed for its first four-digit year to place the node and
    **printed verbatim**, so an approximate date reads as approximate.
    """

    EMBLEM = False
    R = 15                              # node radius

    def __init__(self, events: list, title: str = "", **kw):
        super().__init__(**kw)
        self.events = [(str(d), t) for d, t in events]
        self.title = title
        years = [self._year(d) for d, _ in self.events]
        lo, hi = min(years), max(years)
        span = (hi - lo) or 1
        # 8% of padding at each end, so the first and last node are not welded
        # to the edge of the rule.
        self.pos = [0.08 + 0.84 * (y - lo) / span for y in years]

    @staticmethod
    def _year(date: str) -> float:
        """The first four-digit year, plus the month as a fraction when one
        is named ("Aug 2026" -> 2026.58). Without it, four events inside one
        year all landed on one point - the GTA 6 history is three months of
        2026. No shipped timeline names a month, so none moves."""
        import re
        # A BC date counts backwards from zero, and an ancient one has fewer
        # than four digits - the tinnitus history runs from "c. 1550 BC" to
        # "Today", and read the old way the papyrus landed at AD 1550.
        bc = re.search(r"(\d{1,4})\s*(?:BC|BCE|B\.C\.)\b", date, re.I)
        if bc:
            return -float(bc.group(1))
        if re.search(r"\b(today|now)\b", date, re.I):
            import datetime
            return float(datetime.date.today().year)
        m = re.search(r"(\d{4})", date) or re.search(r"\b(\d{1,3})\s*(?:AD|CE)\b",
                                                      date, re.I)
        if not m:
            return 0.0
        mo = re.search(r"\b(jan|feb|mar|apr|may|jun|jul|aug|sep|oct|nov|dec)",
                       date.lower())
        months = "jan feb mar apr may jun jul aug sep oct nov dec".split()
        return float(m.group(1)) + (months.index(mo.group(1)) / 12 if mo else 0.0)

    def content(self, out: Image.Image, f: float) -> None:
        d = ImageDraw.Draw(out, "RGBA")
        fr, br = self.frame, self.brand
        top = self.heading(out, self.title, f)

        x0, x1 = self.margin, fr.w - self.margin
        cy = top + int((fr.h - top) * 0.46)

        # The axis draws across first, ahead of any node - the same gesture the
        # comparison's dividing rule makes, and for the same reason: the shape
        # of the argument is established before it has any content in it.
        e = self.open_p(f, 0.9)
        d.line([(x0, cy), (x0 + (x1 - x0) * e, cy)], fill=br.primary + (150,),
               width=4)

        date_font, label_font = _font(40), _font(34)
        for i, (date, text) in enumerate(self.events):
            p = self.due(i, len(self.events), f)
            if p < 0:
                continue
            a = int(255 * min(1.0, p))
            cx = x0 + (x1 - x0) * self.pos[i]
            # Alternating sides. Two adjacent dates in the same decade would
            # otherwise set their labels on top of each other, and this is
            # cheaper and more legible than collision detection.
            up = i % 2 == 0
            rr = int(self.R * ease_out(min(1.0, p)))

            # A tick down to the axis, so a node far from its label still reads
            # as belonging to a point in time rather than floating.
            d.ellipse([cx - rr, cy - rr, cx + rr, cy + rr],
                      fill=br.bg + (255,), outline=br.primary + (a,), width=4)
            d.ellipse([cx - 5, cy - 5, cx + 5, cy + 5], fill=br.primary + (a,))

            stem = 96
            sy = cy - stem if up else cy + stem
            d.line([(cx, cy - self.R if up else cy + self.R), (cx, sy)],
                   fill=br.primary + (int(a * 0.6),), width=3)

            ty = sy - 96 if up else sy + 10
            # **The label is centred on the node, but clamped to the
            # margins.** The first and last node sit 8% in from each end,
            # which is not half a label's width - the 2024 label ran off the
            # right edge on the first render. Clamping rather than shrinking
            # the axis padding: a label that is 30px off-centre from its own
            # stem still reads as belonging to it, and a timeline squeezed
            # into the middle 60% of the frame does not.
            lines = wrap(d, text, label_font, 300)[:3]
            # An upper label sits *above* its stem. It used to start a fixed
            # 96px above the stem's end, so a two-line label hung down over
            # the stem and the line ran up through the text (GTA 6 cut,
            # 2026-10-20). Measure the block and stand it on the stem.
            if up:
                ty = sy - (52 + len(lines) * 40) - 8
            half = max([d.textlength(ln, font=label_font) for ln in lines]
                       + [d.textlength(date, font=date_font)]) / 2 + 8
            tx = max(self.margin + half, min(fr.w - self.margin - half, cx))
            d.text((tx, ty), date, font=date_font, fill=br.primary + (a,),
                   anchor="ma")
            for j, ln in enumerate(lines):
                d.text((tx, ty + 52 + j * 40), ln, font=label_font,
                       fill=br.ink + (a,), anchor="ma")


class Chart(Beat):
    """A line drawing itself left to right, with the turn marked.

    The beat the crypto channel has been missing since the first video. `bars`
    compares magnitudes at one moment; it cannot show a **trajectory**, and a
    trajectory is what almost every crypto sentence is about. Drawing it as a
    line that travels means the shape arrives in the same order the sentence
    describes it, which a static chart image can never do.

    **It is deliberately unlabelled on the y axis.** A chart with numbers up
    the side is a claim about magnitude that dates the video the moment it is
    uploaded; a chart with a shape is a claim about *behaviour*, which does
    not. If the script needs the number, that is a `stat`. This is the same
    rule the whole channel follows about dated figures, applied to a graphic.

    `marker` is the one moment the sentence is about - an index into the
    series. It lands on its own reveal, after the line has travelled past it,
    with a dropped rule to the axis and a caption. That second phase is the
    beat's whole payload: the line is context, the marker is the point.

    payload: (series, title, marker, note, axis)
      series - [float, ...], any scale; it is normalised
      marker - index into `series`, or None for a line with no marked moment
      axis   - optional dict (2026-12-09, his review: "on the bottom of the
               chart add time stamps maybe and mark the half hour time
               bracket we are talking about in red, use the finger pointer"):
               `ticks` [(index, label)] under the axis; `band` (i0, i1,
               label, reveal) - a red stretch of time with a bracket and its
               label under the axis, and a 👈 on it, landing on that reveal;
               `marker_at` - the reveal the marker lands on (default 1)
    """

    EMBLEM = False

    def __init__(self, series: list, title: str = "", marker: int | None = None,
                 note: str = "", axis: dict | None = None, **kw):
        super().__init__(**kw)
        self.series = [float(v) for v in series]
        self.title, self.marker, self.note = title, marker, note
        self.axis = dict(axis or {})

    def content(self, out: Image.Image, f: float) -> None:
        d = ImageDraw.Draw(out, "RGBA")
        fr, br = self.frame, self.brand
        top = self.heading(out, self.title, f)

        x0, x1 = self.margin, fr.w - self.margin
        y1 = fr.h - int(fr.h * 0.16)
        y0 = top + 40
        if fr.h > fr.w:
            # **Portrait: fix the plot box and centre it, rather than letting
            # it fill the band.** A 9:16 frame leaves ~1300px of height against
            # a 1080px width, so the landscape geometry draws a chart half
            # again taller than it is wide — and a trajectory read on a box
            # that shape stops reading as a trajectory at all: the same climb
            # becomes a near-vertical wall and the drain becomes a cliff, which
            # is a different claim about behaviour from the one the series
            # makes. The box is pinned to 0.66 of its own width (a little
            # flatter than 3:2) and centred in whatever the heading leaves, so
            # the *shape* is the same shape the long form draws. The slack goes
            # above and below, where a drawn beat burns no caption anyway.
            #
            # Landscape is untouched — `fr.h > fr.w` is false there, so every
            # shipped 16:9 render is byte-identical.
            ph = min(y1 - y0, int((x1 - x0) * 0.66))
            mid = (y0 + y1) / 2
            y0, y1 = int(mid - ph / 2), int(mid + ph / 2)
        lo, hi = min(self.series), max(self.series)
        rng = (hi - lo) or 1.0
        pts = [(x0 + (x1 - x0) * i / (len(self.series) - 1),
                y1 - (y1 - y0) * (v - lo) / rng)
               for i, v in enumerate(self.series)]

        # The plate: an axis and three hairlines, in before the line arrives.
        e = self.open_p(f, 0.7)
        for k in (0.0, 0.5, 1.0):
            gy = y1 - (y1 - y0) * k
            d.line([(x0, gy), (x0 + (x1 - x0) * e, gy)],
                   fill=br.primary + (34,), width=2)
        d.line([(x0, y0), (x0, y1)], fill=br.primary + (90,), width=3)
        d.line([(x0, y1), (x0 + (x1 - x0) * e, y1)],
               fill=br.primary + (90,), width=3)

        n_pts = len(self.series)

        def xat(i: float) -> float:
            return x0 + (x1 - x0) * i / (n_pts - 1)

        for i, label in self.axis.get("ticks", ()):
            x = xat(i)
            anchor = "la" if i <= 0 else "ra" if i >= n_pts - 1 else "ma"
            d.line([(x, y1), (x, y1 + 10)], fill=br.primary + (int(150 * e),), width=3)
            d.text((x, y1 + 16), label, font=_font(30), fill=br.ink + (int(190 * e),),
                   anchor=anchor)

        # The line itself travels on the first reveal's span, so it is drawing
        # while the sentence that describes it is being spoken.
        p = self.span_p(0, f, cap=2.6)
        if p <= 0:
            return
        band = self.axis.get("band")
        finger = None
        if band:
            # A stretch of time in red: shaded over the plot, a bracket and its
            # times under the axis, the finger right of it.
            i0, i1, label, k = band
            bp = self.due(k, k + 1, f)
            if bp >= 0:
                a = min(1.0, bp)
                bx0, bx1 = xat(i0), xat(i1)
                if bx1 - bx0 < 20:
                    c = (bx0 + bx1) / 2
                    bx0, bx1 = c - 10, c + 10
                d.rectangle([bx0, y0, bx1, y1], fill=LOSS + (int(80 * a),))
                for bx in (bx0, bx1):
                    d.line([(bx, y0), (bx, y1)], fill=LOSS + (int(230 * a),), width=3)
                d.line([(bx0, y1 + 2), (bx0, y1 + 12), (bx1, y1 + 12), (bx1, y1 + 2)],
                       fill=LOSS + (int(255 * a),), width=4)
                # A tall frame is narrow: the times sat on the day ticks' row and
                # ran into "Day 19" / "Day 20" (2026-12-09). There they go a row
                # lower, on a short stem from the bracket.
                ly = y1 + 16
                if fr.h > fr.w:
                    ly = y1 + 62
                    cx = (bx0 + bx1) / 2
                    d.line([(cx, y1 + 12), (cx, ly - 4)], fill=LOSS + (int(255 * a),), width=3)
                d.text(((bx0 + bx1) / 2, ly), label, font=_font(32),
                       fill=LOSS + (int(255 * a),), anchor="ma")
                finger = (bx1 + 12, y1 - (y1 - y0) * 0.16, min(1.0, bp / 0.6))
        partial(d, pts, p, br.primary, 6)

        # A soft fill under the travelled part. Not decoration - it is what
        # separates "a line" from "a quantity over time" at a glance.
        n = max(2, int(len(pts) * p))
        if n >= 2:
            poly = pts[:n] + [(pts[n - 1][0], y1), (pts[0][0], y1)]
            shade = Image.new("RGBA", fr.size, (0, 0, 0, 0))
            ImageDraw.Draw(shade).polygon(poly, fill=br.primary + (46,))
            out.paste(Image.alpha_composite(out.convert("RGBA"), shade
                                            ).convert("RGB"), (0, 0))
            d = ImageDraw.Draw(out, "RGBA")
            partial(d, pts, p, br.primary, 6)
        if finger:
            # Over the fill, not under it.
            from ...core.vertical import emoji_image
            fx, fy, pop = finger
            side = 58 if fr.h > fr.w else 66
            im = emoji_image("👈", max(8, int(side * (0.5 + 0.5 * pop))))
            out.paste(im, (int(fx), int(fy - im.height / 2)), im)
            d = ImageDraw.Draw(out, "RGBA")

        if self.marker is None:
            return
        # Phase two: the marked moment, on its own reveal and only once the
        # line has actually reached it.
        k = self.axis.get("marker_at", 1)
        mp = self.due(k, k + 1, f)
        reached = p >= self.marker / (len(pts) - 1)
        if mp < 0 or not reached:
            return
        mx, my = pts[self.marker]
        a = int(255 * min(1.0, mp))
        rr = int(16 * ease_out(min(1.0, mp)))
        d.line([(mx, my), (mx, y1)], fill=br.primary + (int(a * 0.55),), width=3)
        d.ellipse([mx - rr - 6, my - rr - 6, mx + rr + 6, my + rr + 6],
                  fill=br.bg + (220,))
        d.ellipse([mx - rr, my - rr, mx + rr, my + rr], fill=br.primary + (a,))
        if self.note:
            nf = _font(40)
            # Flip the caption to the left of the marker when it would run off
            # the right edge - a note clipped by the frame is worse than none.
            anchor = "ls" if mx < fr.w * 0.62 else "rs"
            dx = 34 if anchor == "ls" else -34
            # **Above the marker, unless the line itself runs through that
            # spot.** A marker on a plateau (a supply curve flattening out)
            # has the rest of the line level with it, and the note printed
            # straight over it. Test the note's box against the line and
            # drop it below the marker only when they meet - a peak or a
            # step up with clear air above keeps the old placement.
            ty = my - 34
            l, t, r, b = d.textbbox((mx + dx, ty), self.note, font=nf,
                                    anchor=anchor)
            hit = any(l - 4 <= px <= r + 4 and t - 8 <= py <= b + 8
                      for px, py in _dense(pts))
            if hit:
                ty = my + 34 + (b - t)
            d.text((mx + dx, ty), self.note, font=nf,
                   fill=br.ink + (a,), anchor=anchor)


class Race(Beat):
    """Balances racing over the same days: one line each, the runner's icon at
    its head with its name and its money, a day counter, the start line dashed.

    Built for `claude-vs-whales` (2026-12-04): three accounts, real daily
    balances. `chart` draws one line and hides its scale on purpose; here the
    money is the point, and who is in front changes.

    Each caption travels the lines to the next day in `stops`, so one race can
    be told over several shots: `since` is the day the shot opens on. The view
    is as tall as the money on screen, so an early gap of $400 is readable and
    the last day's fall has room.

    payload: (runners, stops, title, since, lead, note)
      runners - [(name, values, icon, colour)]; values one per day from day 0,
                icon an image path or an emoji, colour RGB
      stops   - the day each caption ends on
      lead    - a runner's name to keep bright while the others dim, or ""
      note    - small print under the title, for what its asterisk means
      points  - [(caption, secs, name)]: a 👈 lands beside that runner's
                label `secs` into the caption and glides to the next one
                named, following the label while the lines still move
                (2026-12-09, his review: "when we say bitcoin is first we
                point at it, claude is last - we point at it ... dont overlap
                with the price and icon ... move with them the finger")
    """

    EMBLEM = False

    def __init__(self, runners: list, stops: list, title: str = "", since: float = 0,
                 lead: str = "", note: str = "", points=None, **kw):
        kw.setdefault("ground", "grid")
        super().__init__(**kw)
        self.runners, self.stops, self.title = runners, stops, title
        self.since, self.lead, self.note = since, lead, note
        self.points = list(points or [])

    @staticmethod
    def _value(values: list, day: float) -> float:
        i = min(int(day), len(values) - 1)
        j = min(i + 1, len(values) - 1)
        return values[i] + (values[j] - values[i]) * (day - i)

    def _icon(self, icon, size: int) -> Image.Image | None:
        from ...core.vertical import emoji_image
        if isinstance(icon, str) and not icon.startswith("/"):
            return emoji_image(icon, size)
        im = Image.open(icon).convert("RGBA")
        im.thumbnail((size, size), Image.LANCZOS)
        return im

    def content(self, out: Image.Image, f: float) -> None:
        fr, br = self.frame, self.brand
        top = self.heading(out, self.title, f)
        d = ImageDraw.Draw(out, "RGBA")
        if self.note:
            d.text((self.col[0], top - 20), self.note, font=_font(26), fill=br.ink + (170,))
        day = float(self.since)
        for i, stop in enumerate(self.stops):
            day += (stop - day) * self.span_p(i, f, cap=self.CAP)

        tall = self.portrait
        x0, x1 = self.margin + 120, fr.w - self.margin - (300 if tall else 400)
        y0, y1 = top + 60, fr.h - int(fr.h * 0.14)
        if tall:
            mid, ph = fr.h * 0.42 + (50 if self.note else 0), (fr.w - 2 * self.margin) * 1.0
            y0, y1 = int(mid - ph / 2), int(mid + ph / 2)

        # As wide as this shot's days, as tall as the money seen so far.
        far = max(self.stops[-1], 1)
        seen = [v for _, vals, _, _ in self.runners
                for v in [*vals[:int(day) + 1], self._value(vals, day)]]
        start = self.runners[0][1][0]
        pad = max(start * 0.012, (max(seen) - min(seen)) * 0.12)
        lo, hi = min(*seen, start) - pad, max(*seen, start) + pad

        def at(k: float, v: float) -> tuple:
            return (x0 + (x1 - x0) * k / far, y1 - (y1 - y0) * (v - lo) / (hi - lo))

        e = self.open_p(f, 0.7)
        sy = at(0, start)[1]
        x = x0
        while x < x0 + (x1 - x0) * e:
            d.line([(x, sy), (min(x + 14, x1), sy)], fill=br.ink + (90,), width=2)
            x += 26
        d.text((x0 - 14, sy), f"${start:,.0f}", font=_font(28), fill=br.ink + (150,),
               anchor="rm")
        if self.note:
            d.text((x1, y1 + 20), f"Day {int(round(day))}", font=_font(52 if tall else 46),
                   fill=br.ink + (255,), anchor="rt")
        else:
            # The day on a badge, top right, bigger (2026-12-09: "add the day
            # somewhere more obvious, maybe the top right and make the font a
            # bit bigger"; it was plain text under the title).
            left = self._day(out, f"Day {int(round(day))}")
            # The three together beside it, moving with the lines (2026-12-09:
            # "a small badge next to the day with the same style ... which
            # shows the current total amount of money ... increase or decrease
            # with the chart").
            self._total(out, sum(self._value(v, day) for _, v, _, _ in self.runners),
                        sum(v[0] for _, v, _, _ in self.runners), left)

        heads = []
        # **Both lines stay visible where they meet** (2026-12-07: "when
        # lines overlap, make sure both are visible"): the first drawn is
        # the widest and each one over it is narrower and a little see-through,
        # so a line on top of another shows the one under it at its edges
        # and through it. Each on its own layer: one RGBA line drawn
        # straight on the frame darkens at every joint.
        widths = (11, 7, 4)
        for r, (name, vals, icon, col) in enumerate(self.runners):
            pts = [at(k, vals[k]) for k in range(int(day) + 1)] + [at(day, self._value(vals, day))]
            dim = bool(self.lead) and name != self.lead
            lay = Image.new("RGBA", out.size, (0, 0, 0, 0))
            ImageDraw.Draw(lay).line(pts, fill=col + (255,), joint="curve",
                                     width=5 if dim else widths[min(r, 2)])
            a = 0.43 if dim else (1.0 if r == 0 else 0.86)
            if a < 1.0:
                lay.putalpha(lay.getchannel("A").point(lambda v, k=a: int(v * k)))
            base = out.convert("RGBA")
            base.alpha_composite(lay)
            out.paste(base.convert("RGB"))
            heads.append([pts[-1][1], pts[-1], name, self._value(vals, day), icon, col, dim])
        d = ImageDraw.Draw(out, "RGBA")
        # The labels keep their order and never touch; each icon stays level
        # with its label, a thin line back to the head of its own run.
        gap = 112
        heads.sort(key=lambda h: h[0])
        for a, b in zip(heads, heads[1:]):
            b[0] = max(b[0], a[0] + gap)
        over = heads[-1][0] - (y1 - 30)
        if over > 0:
            heads[-1][0] -= over
            for a, b in zip(reversed(heads[:-1]), reversed(heads)):
                a[0] = min(a[0], b[0] - gap)
        for ly, (hx, hy), name, val, icon, col, dim in heads:
            a = 130 if dim else 255
            lx = hx + 34
            d.line([(hx, hy), (lx, ly)], fill=col + (a,), width=3)
            d.ellipse([hx - 9, hy - 9, hx + 9, hy + 9], fill=col + (a,))
            im = self._icon(icon, 72)
            if im is not None:
                out.paste(im, (int(lx), int(ly - im.height / 2)), im)
                d = ImageDraw.Draw(out, "RGBA")
            d.text((lx + 88, ly - 2), name, font=_font(30), fill=br.ink + (a,), anchor="ls")
            # Money in profit green, a loss red - not the line's colour
            # (2026-12-07: "green prices for profit").
            start = self.runners[0][1][0]
            money = (GAIN if round(val) > start else LOSS if round(val) < start
                     else br.ink)
            d.text((lx + 88, ly + 2), f"${val:,.0f}", font=_font(44), fill=money + (a,),
                   anchor="lt")
        self._point(out, f, {name: (lx, ly) for ly, (hx, hy), name, *_ in heads
                             for lx in [hx + 34]})

    def _day(self, out: Image.Image, text: str, emoji: str = "📅", right: float | None = None,
             fill=(255, 255, 255), width_of: str | None = None) -> float:
        """📅 and the day on a dark badge, the chapter cards' own (`reel._day`),
        level with the title on the right. Returns the badge's left edge.
        `width_of`: the text the badge is sized for, so a number that changes
        never makes it jump."""
        from PIL import ImageFont
        from ...core.vertical import emoji_image
        from .reel import FONT_LABEL
        size = 58 if self.portrait else 66
        f = ImageFont.truetype(FONT_LABEL, size)
        d = ImageDraw.Draw(out, "RGBA")
        bb = d.textbbox((0, 0), text.upper(), font=f)
        wb = d.textbbox((0, 0), (width_of or text).upper(), font=f)
        cap = bb[3] - bb[1]
        e = emoji_image(emoji, int(size * 1.05))
        gap = size * 0.32
        pw = max(bb[2] - bb[0], wb[2] - wb[0]) + e.width + gap + size * 1.0
        ph = max(cap, e.height) + size * 0.6
        x = (self.frame.w - self.margin if right is None else right) - pw
        y = self.head_y + 22 - ph / 2
        d.rounded_rectangle([x, y, x + pw, y + ph], radius=int(ph * 0.26),
                            fill=(12, 12, 16, 235), outline=(255, 255, 255, 200), width=2)
        out.paste(e, (int(x + size * 0.5), int(y + (ph - e.height) / 2)), e)
        d = ImageDraw.Draw(out, "RGBA")
        d.text((x + size * 0.5 + e.width + gap, y + (ph - cap) / 2 - bb[1]), text.upper(),
               font=f, fill=tuple(fill) + (255,))
        return x

    def _total(self, out: Image.Image, total: float, start: float, right: float) -> None:
        """💰 and the three accounts' money together, left of the day: green
        above where they started, red below."""
        col = GAIN if round(total) > start else LOSS if round(total) < start else (255, 255, 255)
        self._day(out, f"${total:,.0f}", "💰", right - (18 if self.portrait else 22), col,
                  width_of="$0,000")

    GLIDE = 0.35    # s the finger takes from one runner to the next

    def _point(self, out: Image.Image, f: float, spots: dict) -> None:
        """The finger right of the named runner's money, pointing back at it."""
        if not self.points or not self.reveals:
            return
        t = self.at(f)
        due = sorted((self.reveals[min(k, len(self.reveals) - 1)] + off, name)
                     for k, off, name in self.points)
        due = [(t0, n) for t0, n in due if t >= t0 and n in spots]
        if not due:
            return
        from ...core.vertical import emoji_image
        w = ImageDraw.Draw(out).textlength("$0,000", font=_font(44))

        def spot(name):
            lx, ly = spots[name]
            return lx + 88 + w + 22, ly

        t0, name = due[-1]
        x, y = spot(name)
        if len(due) > 1:
            p = min(1.0, (t - t0) / self.GLIDE)
            p = p * p * (3 - 2 * p)
            px, py = spot(due[-2][1])
            x, y = px + (x - px) * p, py + (y - py) * p
        side = 58 if self.portrait else 66
        pop = min(1.0, (t - due[0][0]) / 0.18)
        im = emoji_image("👈", max(8, int(side * (0.5 + 0.5 * pop))))
        out.paste(im, (int(x), int(y - im.height / 2)), im)

    CAP = 3.0       # the longest one caption's travel takes

    @classmethod
    def draws(cls, payload, reveals, start: float, hold: float) -> list:
        """(start, seconds) of every stretch where the lines move - for the
        sound under them, `span_p`'s clock exactly."""
        since, stops = float(payload[3]) if len(payload) > 3 else 0.0, list(payload[1])
        rv = list(reveals or [])
        out, day = [], since
        for i, stop in enumerate(stops):
            src = rv[i] if i < len(rv) else start
            nxt = rv[i + 1] if i + 1 < len(rv) else start + hold
            span = nxt - src
            if abs(stop - day) > 0.01:
                if span <= 0.08:
                    out.append((src, 0.44))
                else:
                    out.append((src + 0.12, min(cls.CAP, max(0.5, span - 0.18))))
            day = stop
        return out


class Audiogram(Beat):
    """A hearing test's chart: one line per ear, drawn as the voice names it.

    Built for `tinnitus-in-one-ear` (2026-11-10), where the script's whole
    argument lands on "a hearing test, one ear at a time, and the two sides
    compared" - and an audiogram *is* that comparison, the one picture a
    clinic actually hands you. The library had nothing that could draw it:
    `chart` normalises one series and hides its axis on purpose.

    It keeps the convention a clinic uses so it reads as the real object:
    pitch runs left to right, low to high; *quieter* sounds sit at the top,
    so a line that sags means that ear needed the sound louder; one ear is
    drawn in O marks, the other in X. Its labels are plain words ("low
    pitch", "high pitch", "heard quieter") rather than Hz and dB HL, because
    the beat claims a *shape* - two ears that do not match - not a reading.
    **Always an example**: put "EXAMPLE" in the title. A drawn audiogram with
    no such word reads as somebody's result.

    Two reveals: the first ear's line travels across its phrase, then the
    second ear's, and the gap between them shades in with `note` beside it.

    payload: (first, second, title, note, names)
      first, second - levels per pitch, low to high, 0 = heard at the
                      quietest level (top) to 100 (bottom); any length >= 2
      names         - the two ears' labels, default ("RIGHT EAR", "LEFT EAR")
    """

    EMBLEM = False
    SECOND = (143, 184, 255)        # the X ear: a cool blue against peach

    def __init__(self, first: list, second: list, title: str = "",
                 note: str = "", names: tuple = ("RIGHT EAR", "LEFT EAR"),
                 **kw):
        super().__init__(**kw)
        self.first = [float(v) for v in first]
        self.second = [float(v) for v in second]
        self.title, self.note, self.names = title, note, names

    def _box(self, top: int) -> tuple[int, int, int, int]:
        fr = self.frame
        x0, x1 = self.margin + 150, fr.w - self.margin - 40
        y0, y1 = top + 70, fr.h - int(fr.h * 0.20)
        if fr.h > fr.w:
            # Portrait: the same flatter-than-square box `chart` pins, so the
            # sag reads as a sag and not a cliff.
            x0 = self.margin + 120
            ph = min(y1 - y0, int((x1 - x0) * 0.95))
            mid = (y0 + y1) / 2 - 40
            y0, y1 = int(mid - ph / 2), int(mid + ph / 2)
        return x0, y0, x1, y1

    def content(self, out: Image.Image, f: float) -> None:
        fr, br = self.frame, self.brand
        top = self.heading(out, self.title, f)
        x0, y0, x1, y1 = self._box(top)
        d = ImageDraw.Draw(out, "RGBA")
        small = _font(30 if fr.h > fr.w else 28)

        def pts(levels):
            n = len(levels)
            return [(x0 + (x1 - x0) * i / (n - 1), y0 + (y1 - y0) * v / 100.0)
                    for i, v in enumerate(levels)]

        # The plate: a grid in before either ear arrives.
        e = self.open_p(f, 0.8)
        a_grid = int(40 * e)
        for k in range(6):
            gy = y0 + (y1 - y0) * k / 5
            d.line([(x0, gy), (x1, gy)], fill=br.primary + (a_grid,), width=2)
        n = len(self.first)
        for i in range(n):
            gx = x0 + (x1 - x0) * i / (n - 1)
            d.line([(gx, y0), (gx, y1)], fill=br.primary + (a_grid,), width=2)
        d.rectangle([x0, y0, x1, y1], outline=br.primary + (int(110 * e),),
                    width=3)
        ia = int(200 * e)
        d.text((x0, y1 + 18), "LOW PITCH", font=small, fill=br.ink + (ia,),
               anchor="la")
        d.text((x1, y1 + 18), "HIGH PITCH", font=small, fill=br.ink + (ia,),
               anchor="ra")
        d.text((x0 - 22, y0), "HEARD", font=small, fill=br.ink + (ia,),
               anchor="ra")
        d.text((x0 - 22, y0 + 34), "QUIETER", font=small, fill=br.ink + (ia,),
               anchor="ra")
        d.text((x0 - 22, y1 - 34), "NEEDS IT", font=small, fill=br.ink + (ia,),
               anchor="rb")
        d.text((x0 - 22, y1), "LOUDER", font=small, fill=br.ink + (ia,),
               anchor="rb")

        a_pts, b_pts = pts(self.first), pts(self.second)
        for k, (line, colour, mark) in enumerate(
                ((a_pts, br.primary, "o"), (b_pts, self.SECOND, "x"))):
            p = self.span_p(k, f, cap=2.2)
            if p <= 0:
                continue
            # The gap shades in under the second ear, as it travels: the
            # part of the picture the sentence is about.
            if k == 1:
                m = max(2, int(math.ceil(len(b_pts) * p)))
                poly = a_pts[:m] + b_pts[:m][::-1]
                shade = Image.new("RGBA", fr.size, (0, 0, 0, 0))
                ImageDraw.Draw(shade).polygon(poly, fill=self.SECOND + (54,))
                out.paste(Image.alpha_composite(out.convert("RGBA"), shade)
                          .convert("RGB"), (0, 0))
                d = ImageDraw.Draw(out, "RGBA")
                # redraw the first ear over the shade
                partial(d, a_pts, 1.0, br.primary, 6)
                self._marks(d, a_pts, 1.0, br.primary, "o")
            partial(d, line, p, colour, 6)
            self._marks(d, line, p, colour, mark)
            # Its name at its own end, once the line gets there: above the
            # upper line's last mark, below the lower one's, so neither name
            # ever has to be matched to a line by colour alone.
            if p >= 0.98:
                ex, ey = line[-1]
                upper = line[-1][1] <= (b_pts if k == 0 else a_pts)[-1][1]
                la = int(255 * min(1.0, (p - 0.98) * 50))
                d.text((ex, ey - 30 if upper else ey + 30), self.names[k],
                       font=_font(34), fill=colour + (la,),
                       anchor="rb" if upper else "rt")

        if self.note:
            np_ = self.due(1, 2, f)
            p2 = self.span_p(1, f, cap=2.2)
            if np_ > 0 and p2 >= 0.99:
                a = int(255 * min(1.0, np_))
                i = max(range(len(b_pts)),
                        key=lambda j: b_pts[j][1] - a_pts[j][1])
                gx = b_pts[i][0]
                gy = (a_pts[i][1] + b_pts[i][1]) / 2
                anchor = "rm" if gx > (x0 + x1) / 2 else "lm"
                dx = -30 if anchor == "rm" else 30
                nf = _font(36)
                l, t, r, b = d.textbbox((gx + dx, gy), self.note, font=nf,
                                        anchor=anchor)
                lines = _dense(a_pts) + _dense(b_pts)
                if any(l - 6 <= px <= r + 6 and t - 10 <= py <= b + 10
                       for px, py in lines):
                    # It would cross a line (a narrow portrait gap): set it
                    # under the chart instead, below the pitch labels.
                    d.text(((x0 + x1) / 2, y1 + 90), self.note, font=nf,
                           fill=br.ink + (a,), anchor="mt")
                else:
                    d.text((gx + dx, gy), self.note, font=nf,
                           fill=br.ink + (a,), anchor=anchor)

    @staticmethod
    def _marks(d, line, p, colour, mark):
        n = len(line)
        for i, (x, y) in enumerate(line):
            if n > 1 and i / (n - 1) > p + 1e-6:
                break
            r = 13
            if mark == "o":
                d.ellipse([x - r, y - r, x + r, y + r], outline=colour + (255,),
                          width=5, fill=(0, 0, 0, 0))
            else:
                d.line([(x - r, y - r), (x + r, y + r)], fill=colour + (255,),
                       width=5)
                d.line([(x - r, y + r), (x + r, y - r)], fill=colour + (255,),
                       width=5)


class Spectrum(Beat):
    """A live frequency plot, with a band marked. The sound, made visible.

    This is the beat tinnitus long form should have had from the start, and
    the argument for it is not visual: `core/soundbed.py` already **generates**
    notched noise, so the notch it cuts is a real number this repo owns. A
    video that says "the notch is cut around your own tone" over a stock photo
    is describing its own audio track without showing it.

    The plot is synthesized rather than analysed - a smooth 1/f curve with a
    notch or a peak rendered into it at `band`. Analysing the actual bed would
    tie a beat's render to an audio file and gain nothing a viewer can see.

    The x axis is logarithmic and **labelled in Hz**, because unlike the
    chart's y axis this is not a dated magnitude - 4 kHz is 4 kHz forever, and
    it is the number a tinnitus viewer is looking for.

    payload: (band, title, note, mode) where
      band - (low_hz, high_hz), the marked region
      mode - "notch" (cut out of the curve) or "peak" (raised)
    """

    EMBLEM = False
    LO, HI = 100.0, 16000.0

    def __init__(self, band: tuple, title: str = "", note: str = "",
                 mode: str = "notch", **kw):
        super().__init__(**kw)
        # **A list of `(low_hz, high_hz, label)` is a set of sounds, named one
        # at a time** (2026-10-28, `what-does-tinnitus-sound-like`). One peak
        # glides from each band to the next as the voice names it - ringing,
        # hissing, humming - so the viewer watches a sound move rather than
        # reading four cards. See `_sounds`.
        self.sounds = ([tuple(b) for b in band]
                       if band and isinstance(band[0], (tuple, list)) else None)
        if self.sounds:
            band = self.sounds[0][:2]
        self.band, self.title, self.note, self.mode = band, title, note, mode

    def _x(self, hz: float, x0: int, x1: int) -> float:
        lo, hi = math.log10(self.LO), math.log10(self.HI)
        q = (math.log10(max(self.LO, min(self.HI, hz))) - lo) / (hi - lo)
        return x0 + (x1 - x0) * q

    def _box(self, top: int) -> tuple[int, int, int, int]:
        fr = self.frame
        x0, x1 = self.margin, fr.w - self.margin
        y0, y1 = top + 40, fr.h - int(fr.h * 0.16)
        if fr.h > fr.w:
            # Portrait pins the plot to 0.66 of its width and centres it, for
            # the reason `Chart` does: the band is taller than the frame is
            # wide, and a frequency plot drawn into it is a wall of spikes.
            # Landscape is untouched.
            ph = min(y1 - y0, int((x1 - x0) * 0.66))
            mid = (y0 + y1) / 2
            y0, y1 = int(mid - ph / 2), int(mid + ph / 2)
        return x0, x1, y0, y1

    def content(self, out: Image.Image, f: float) -> None:
        if self.sounds:
            return self._sounds(out, f)
        fr, br = self.frame, self.brand
        top = self.heading(out, self.title, f)
        x0, x1, y0, y1 = self._box(top)

        d = ImageDraw.Draw(out, "RGBA")
        e = self.open_p(f, 0.7)
        d.line([(x0, y1), (x0 + (x1 - x0) * e, y1)],
               fill=br.primary + (90,), width=3)

        tick_font = _font(28)
        for hz in (100, 500, 1000, 2000, 4000, 8000, 16000):
            gx = self._x(hz, x0, x1)
            d.line([(gx, y0), (gx, y1)], fill=br.primary + (24,), width=1)
            lbl = f"{hz // 1000}k" if hz >= 1000 else str(hz)
            d.text((gx, y1 + 14), lbl, font=tick_font,
                   fill=br.ink + (int(150 * e),), anchor="ma")

        # The curve. Moving, always - a still spectrum reads as a screenshot,
        # and the one thing a viewer knows about a frequency plot is that it
        # dances. The jitter is per-band and slow enough not to strobe.
        t = self.at(f)
        n = 240
        notch_p = self.due(1, 2, f)
        lo_hz, hi_hz = self.band
        ys, xs = [], []
        for i in range(n + 1):
            q = i / n
            hz = self.LO * (self.HI / self.LO) ** q
            # 1/f rolloff, which is what broadband noise actually looks like.
            v = 0.72 - 0.40 * q
            v += 0.05 * math.sin(t * 1.7 + q * 22) + 0.03 * math.sin(t * 2.9 + q * 51)
            if notch_p > 0 and lo_hz <= hz <= hi_hz:
                # The notch or the peak, eased in on its own reveal so the
                # shape changes exactly when the voice says it does.
                mid = (math.log10(hz) - math.log10(lo_hz)) / max(
                    1e-6, math.log10(hi_hz) - math.log10(lo_hz))
                depth = math.sin(mid * math.pi) * ease_out(min(1.0, notch_p))
                v += depth * (0.62 if self.mode == "peak" else -0.46)
            xs.append(x0 + (x1 - x0) * q)
            ys.append(y1 - (y1 - y0) * max(0.02, v))

        pts = list(zip(xs, ys))
        p = self.span_p(0, f, cap=2.2)
        if p <= 0:
            return

        k = max(2, int(len(pts) * p))
        fill = Image.new("RGBA", fr.size, (0, 0, 0, 0))
        ImageDraw.Draw(fill).polygon(
            pts[:k] + [(pts[k - 1][0], y1), (pts[0][0], y1)],
            fill=br.primary + (54,))
        out.paste(Image.alpha_composite(out.convert("RGBA"), fill
                                        ).convert("RGB"), (0, 0))
        d = ImageDraw.Draw(out, "RGBA")
        partial(d, pts, p, br.primary, 5)

        if notch_p <= 0:
            return
        # The marked band: two uprights and the label between them. Drawn over
        # the curve, because it is the thing the sentence is about.
        a = int(255 * min(1.0, notch_p))
        bx0, bx1 = self._x(lo_hz, x0, x1), self._x(hi_hz, x0, x1)
        for bx in (bx0, bx1):
            d.line([(bx, y0), (bx, y1)], fill=br.primary + (int(a * 0.7),),
                   width=3)
        if self.note:
            d.text(((bx0 + bx1) / 2, y0 - 6), self.note, font=_font(38),
                   fill=br.ink + (a,), anchor="ma")

    def _sounds(self, out: Image.Image, f: float) -> None:
        """The sounds mode: reveal 0 draws a quiet floor across the axis, and
        each later reveal moves one peak to the band that sound sits in.

        **The axis says LOW and HIGH, not Hz.** The single-band mode labels
        hertz because the notch it draws is a number this repo cuts. Where a
        ringing or a hum sits is a description, and the sources describe it
        in words - "high-pitched", "low-frequency" - so a kHz scale under it
        would be a precision nobody measured.

        The floor is flat and low rather than the 1/f slope, so a peak at the
        bass end reads as a sound rising out of quiet, the same as one at the
        treble end, instead of a bump on a hill."""
        fr, br = self.frame, self.brand
        top = self.heading(out, self.title, f)
        x0, x1, y0, y1 = self._box(top)

        d = ImageDraw.Draw(out, "RGBA")
        e = self.open_p(f, 0.7)
        d.line([(x0, y1), (x0 + (x1 - x0) * e, y1)],
               fill=br.primary + (90,), width=3)
        for hz in (100, 500, 1000, 2000, 4000, 8000, 16000):
            gx = self._x(hz, x0, x1)
            d.line([(gx, y0), (gx, y1)], fill=br.primary + (24,), width=1)
        ends = _font(30)
        a_end = int(160 * e)
        d.text((x0, y1 + 16), "LOW", font=ends, fill=br.ink + (a_end,),
               anchor="la")
        d.text((x1, y1 + 16), "HIGH", font=ends, fill=br.ink + (a_end,),
               anchor="ra")
        d.text(((x0 + x1) / 2, y1 + 16), "PITCH", font=ends,
               fill=br.ink + (int(a_end * 0.6),), anchor="ma")

        # Which sound is current, and how far the glide into it has gone.
        cur, g = -1, 0.0
        for i in range(len(self.sounds)):
            p = self.span_p(i + 1, f, cap=0.8)
            if p > 0:
                cur, g = i, p
        if cur < 0:
            lo_hz = hi_hz = None
            depth = 0.0
        elif cur == 0:
            lo_hz, hi_hz = self.sounds[0][:2]
            depth = g
        else:
            (plo, phi, _), (clo, chi, _) = self.sounds[cur - 1], self.sounds[cur]
            # In log space, so a glide from 6 kHz to 150 Hz moves at an even
            # speed across the axis rather than dashing through the treble.
            lo_hz = 10 ** (math.log10(plo) + (math.log10(clo) - math.log10(plo)) * g)
            hi_hz = 10 ** (math.log10(phi) + (math.log10(chi) - math.log10(phi)) * g)
            depth = 1.0

        t = self.at(f)
        n = 240
        xs, ys = [], []
        for i in range(n + 1):
            q = i / n
            hz = self.LO * (self.HI / self.LO) ** q
            v = 0.16 - 0.04 * q
            v += 0.03 * math.sin(t * 1.7 + q * 22) + 0.02 * math.sin(t * 2.9 + q * 51)
            if depth > 0 and lo_hz <= hz <= hi_hz:
                mid = (math.log10(hz) - math.log10(lo_hz)) / max(
                    1e-6, math.log10(hi_hz) - math.log10(lo_hz))
                # A breath of movement on the peak too, so it is a sound and
                # not a bar.
                v += math.sin(mid * math.pi) * depth * (
                    0.66 + 0.04 * math.sin(t * 3.3))
            xs.append(x0 + (x1 - x0) * q)
            ys.append(y1 - (y1 - y0) * max(0.02, v))

        pts = list(zip(xs, ys))
        p = self.span_p(0, f, cap=2.2)
        if p <= 0:
            return
        k = max(2, int(len(pts) * p))
        fill = Image.new("RGBA", fr.size, (0, 0, 0, 0))
        ImageDraw.Draw(fill).polygon(
            pts[:k] + [(pts[k - 1][0], y1), (pts[0][0], y1)],
            fill=br.primary + (54,))
        out.paste(Image.alpha_composite(out.convert("RGBA"), fill
                                        ).convert("RGB"), (0, 0))
        d = ImageDraw.Draw(out, "RGBA")
        partial(d, pts, p, br.primary, 5)

        if cur < 0:
            return
        bx0, bx1 = self._x(lo_hz, x0, x1), self._x(hi_hz, x0, x1)
        a = int(255 * min(1.0, depth))
        for bx in (bx0, bx1):
            d.line([(bx, y0), (bx, y1)], fill=br.primary + (int(a * 0.7),),
                   width=3)
        # The old name is gone before the new one arrives: a crossfade sets
        # two words on one spot and mid-glide reads as neither. Held inside
        # the plot so a sound at either end of the axis is not cut off.
        lab = _font(44)
        names = [(self.sounds[cur][2], max(0.0, 2 * g - 1) if cur else 1.0)]
        if cur:
            names.append((self.sounds[cur - 1][2], max(0.0, 1 - 2 * g)))
        for text, w8 in names:
            if not text or w8 <= 0:
                continue
            half = lab.getlength(text) / 2
            cx = min(max((bx0 + bx1) / 2, x0 + half), x1 - half)
            d.text((cx, y0 - 10), text, font=lab,
                   fill=br.ink + (int(a * w8),), anchor="md")
