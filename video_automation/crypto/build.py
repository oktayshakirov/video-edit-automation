"""Assemble a crypto short: narration, picture track, captions.

Same three-layer order as the tinnitus format — measure the voice first, cut the
picture to it, burn captions last. What differs is that the picture here is a
sequence of the site's own photographs rather than one generated backdrop, so
there is a shot list and it has to line up with the sentences.
"""

from __future__ import annotations

import shutil
import subprocess
from pathlib import Path

from ..core import samples, sfx
from ..core.brand import CRYPTO, Brand
from ..core.frame import VERTICAL, Frame
from ..core.vertical import (add_caption_emoji, render_caption_karaoke,
                             render_text_png)
from ..core.voiceover import (SHORT_CAPTION_MAX_W, build_narration_aligned,
                              caption_window, profile_args)
from ..core.vertical import (FONT_CAPTION, FONT_CAPTION_INDEX,
                             FONT_KARAOKE_BOX, FONT_KARAOKE_BOX_INDEX)
from .shots import (ChecklistShot, PhotoShot, Shot, caption_sprite, logo_mark,
                    plan_shots, render_shots, roam_anchors)

FLOW_LAG = 0.30                 # a mark lands just after the word that earns it
_DEFAULT_MUSIC = object()       # sentinel: resolves to music.track("night-drift")


HOLD_LEAD = 0.25                # the opener is gone this long before the line
HOLD_MOST = 4.0                 # never hold an opener longer than this extra
HOLD_TRIM = 0.6                 # ...and never cut one shorter by more than this
HOLD_MIN = 0.35                 # what is left of its hold after a trim


def settle_opener(ov, starts: list[float], lead: float = HOLD_LEAD,
                  most: float = HOLD_MOST, trim: float = HOLD_TRIM) -> float:
    """Move an opener's exit so no bare frame sits between it and the captions.

    Captions resume with the first sentence that starts once the opener has
    gone (`shorts.md`, "Captions never run under an opener"). Two cases leave
    the frame without type, and both are closed by moving the exit, never by
    captioning under the opener:

    * **A sentence starts just before the opener would leave** - within
      `trim` seconds. It would be muted whole, to the sentence after it. The
      opener leaves early instead, on that sentence's first frame, provided
      `HOLD_MIN` of its hold survives.
    * **The next sentence starts well after it leaves.** The opener stays
      until `lead` before that sentence, at most `most` seconds longer.

    Returns the change in seconds (negative for a trim). An overlay without
    `exit_at` is left alone. The exit animation and its sound read `exit_at`
    when they run, so both move with it.
    """
    if not hasattr(ov, "exit_at"):
        return 0.0
    length = ov.end - ov.exit_at
    floor = getattr(ov, "start", 0.0) + getattr(ov, "land", 0.0) + HOLD_MIN + length
    early = [a for a in starts if ov.end - trim <= a < ov.end and a >= floor]
    if early:
        delta = early[0] - ov.end
    else:
        nxt = next((a for a in starts if a >= ov.end), None)
        if nxt is None:
            return 0.0
        delta = min(nxt - lead - ov.end, most)
        if delta < 0.35:
            return 0.0
    ov.exit_at += delta
    ov.end += delta
    return delta


def sentence_spans(sentences: list, captions: list) -> list[tuple[float, float]]:
    """Map each sentence onto the span its captions occupy.

    Captions are held until the next one starts, so a sentence's last caption
    already stretches across the gap that follows it. That is what the picture
    wants too — a shot should carry the pause, not cut away into silence.
    """
    spans, i = [], 0
    for s in sentences:
        chunks = len(s)
        spans.append((captions[i].start, captions[i + chunks - 1].end))
        i += chunks
    return spans


def caption_line(shots: list[Shot], y_frac: float,
                 floor: float | None = None,
                 frame: Frame = VERTICAL) -> float:
    """One y for every caption in the piece, clearing the lowest photograph.

    Captions sit **under the photograph, not over it**: every source image is
    landscape, so even cropped it leaves a band of blurred backdrop below, and
    that band is where the type belongs. Putting it over the photo covers the
    thing it is describing and wastes the empty space.

    But **the y has to be the same for every shot**, not measured per shot.
    Captions are held until the next one starts, and shots dissolve over
    `XFADE`, so the outgoing sentence's last caption is still on screen while
    the incoming photograph is already visible. With a per-shot y the type
    jumped mid-dissolve, and on the shots whose photographs sit lowest it jumped
    *into* the incoming picture. Solving the worst case solves all of them: take
    the lowest caption line any shot needs and hold every caption there.

    The cost is that the tightest shots get slightly more air under the photo
    than they strictly need, which nobody notices. The jump, everybody did.
    """
    floor = frame.caption_floor if floor is None else floor
    lows = [y_frac]
    for sh in shots:
        if getattr(sh, "window", None):
            # A framed clip or still: the caption block (up to four lines,
            # ~116px above its centre) clears the window's bottom strip.
            from ..core.window import layout as _window_layout
            L = _window_layout(frame)
            lows.append((L.y + L.h + 140) / frame.h)
            continue
        if sh.image is None:
            continue
        # Measured at f=0.5, the middle of the Ken Burns move; the drift over a
        # five-second shot is small next to the margin below.
        # `pop` is passed because it moves the frame's top edge; `parallax`
        # and `isolate` change nothing about the box and are left off, so
        # measuring never runs a model it does not need.
        _, y, _, h = PhotoShot(sh.image, sh.zoom, sh.pan,
                               sh.aspect, sh.bias, frame=frame,
                               pop=getattr(sh, "pop", False)).photo_box(0.5)
        lows.append((y + h + 96) / frame.h)
    return min(max(lows), floor)


def _short_factory(shot: Shot, frame: Frame, brand: Brand = CRYPTO):
    """Build a non-photograph shot for the vertical format.

    **This exists so a short can carry video, and it is the one change that
    answers "the site's images alone look boring".** `render_shots` has taken a
    `factory` since long form needed one; the shorts simply never passed it, so
    they fell through to the checklist branch and a `Shot(clip=...)` in a short
    silently rendered as an empty checklist rather than raising.

    `ChecklistShot` stays the beat for a judged list rather than deferring to
    `longform.beats.Checklist`: the long-form beats lay a content column beside
    a picture column at 1920, and that geometry scaled to a 1080-wide frame puts
    a 660px picture column at 371px beside a 562px content column. It is the
    vertical-native beat and there is no reason to replace it.

    **It takes `brand` now, like everything else here.** It was the last drawn
    object holding thecrypto.wiki's palette as module constants, which is why
    `video-tinnitus-short` had to record "do not use `checklist` here" — the
    strongest beat in the format, ruled out on the second site by a hard-coded
    colour. That restriction is lifted.

    `grid` and `steps` **do** transfer, but only because they were given real
    portrait layouts — one column of wide cards, and a track that runs down
    instead of across. Scaling the landscape versions would have given a 293px
    card and a 216px step slot, which is why this file previously recorded them
    as untransferable. They are the answer to "every list looks the same" in
    9:16 exactly as they were in 16:9.
    """
    if shot.clip is not None:
        from ..longform.clip import VideoShot
        # **`label=None`, always.** Long form puts a big centred statement on a
        # clip because it burns no captions (`callouts=None`); a short burns one
        # on every line, so a label would print the same words twice in two
        # places — which is the exact fault the drawn-beat branch below already
        # avoids by suppressing captions. The caption is the statement here.
        # **The notice card is the exception** (2026-10-28): it is a warning,
        # not a statement, and the sound samples' lower-your-volume card has
        # to be on screen in the Short too.
        from ..longform.meta import is_notice
        label = shot.payload if is_notice(shot.payload) else None
        return VideoShot(shot.clip, shot.hold, frame=frame, brand=brand,
                         zoom=(1.0 if getattr(shot, "raw", False) else
                               shot.zoom if shot.zoom > 1.0 else 1.06),
                         **({"dim": 1.0, "saturation": 1.0}
                            if getattr(shot, "raw", False) else {}),
                         label=label, note=shot.note, begin=shot.clip_at,
                         ax=shot.clip_ax, ay=shot.clip_ay)
    if shot.graphic in ("grid", "steps", "bars", "logos", "chapter", "voice", "phones",
                        "diagram", "dial", "split", "chart", "race",
                        "replicate", "pool", "reel", "post",
                        "spotlight", "blindsign", "spectrum",
                        "shares", "sweep", "mnemonic", "stake",
                        "behind", "pile", "lookalike", "audiogram",
                        # 2026-11-26, laid out for 9:16 from the start.
                        "book", "distill", "diff",
                        "ask", "playtime", "shelf", "drop", "chat", "tiles",
                        "ratio", "say", "lesson", "searchbar",
                        "airgap", "relay", "breach", "diary", "reserve", "ponzi", "peers",
                        "honeypot", "tiers", "lesson", "wall",
                        # 2026-12-02: placed by hand, each layer with its
                        # own 9:16 place (`v`, `beats/scene.py`).
                        "scene"):
        # **`dial` joined this set 2026-09-13, and it is the first beat that
        # prefers portrait.** A radial scale is as tall as it is wide, so
        # where `gauge`'s horizontal track leaves a 9:16 frame two thirds
        # empty this one fills it, with the readout under the hub and the
        # burned caption clearing it below. Its reveal count is not
        # `len(payload[0])` — a scale drawn with no needle is one reveal and
        # a scale with one is two — so it goes through `item_count` below
        # rather than the node-count shortcut.
        #
        # **`chart` joined this set 2026-09-27**, and it was the first of the
        # five full-width beats to be asked for in 9:16. It needed one change
        # (`Chart.content`): portrait pins the plot box to 0.66 of its width
        # and centres it, because the landscape geometry fills the band and a
        # 1080x1300 plot box turns the same series into a wall and a cliff.
        # Its reveal count is 1 or 2 depending on whether a `marker` was
        # given, which `item_count` already knew — so nothing below needed
        # touching. `timeline`, `map` and `anatomy` are still landscape-only:
        # none has been asked for in a Short yet and none should be
        # whitelisted until it is, and looked at on a frame. **`spectrum`
        # joined 2026-10-28** for its sounds mode, with the plot box pinned
        # the way `chart`'s is.
        #
        # **`diagram` joined this set 2026-09-10.** Its portrait layout runs
        # the causal chain down the frame with the feedback arrow (`loop=True`)
        # returning up an inset left channel — see `longform/beats.py`. Reveal
        # sizing already works: `payload[0]` is the node list, so
        # `len(sh.payload[0])` below is the node count with no special case.
        # `gauge` and `callout` are still landscape-only — a horizontal scale
        # and a bordered photo do not earn their space in 9:16.
        #
        # **These are portrait-safe.** `Grid` drops to one
        # column up to four items and `Steps` turns its track ninety degrees;
        # see `longform/beats.py`. Scaling the landscape layouts would give a
        # 293px card and a 216px step slot, which is why they were declared
        # untransferable before they were made to transfer. `Bars` needs no
        # portrait variant: it was already full-width and centred vertically,
        # and a bar is the one graphic that reads *better* in a narrow frame,
        # because the same ratio is drawn over a shorter run.
        #
        # **`logos` and `chapter` joined them, and both were asked for.**
        # `Logos` lays a 2x2 of brand cards in portrait rather than a row of
        # four (a stacked tile is 240px tall and its wordmark stops being
        # readable), and it is the answer to "when you say the exchanges, show
        # the exchanges" — the names *are* the content and the site owns 27
        # brand cards. `Chapter` needed no portrait work at all: it wraps to
        # the frame and centres on both axes, which in 9:16 is a full-screen
        # statement — the strongest way a short can land its closing line, and
        # it burns no caption over itself because `build` already suppresses
        # captions on any shot with a `graphic`.
        from ..longform.beats import BEATS
        # `ground` and `emblem` go through as `make_beat` passes them: until
        # 2026-11-25 this call dropped both, so every Short's
        # `ground="grid"` beat drew on the water backdrop instead of the
        # ruled ground (seen on `bitcoin-ponzi`'s first cut).
        return BEATS[shot.graphic](*shot.payload, brand=brand, frame=frame,
                                   backdrop=shot.backdrop,
                                   reveals=shot.reveals, marks=shot.marks,
                                   start=shot.start, hold=shot.hold,
                                   **({"ground": shot.ground}
                                      if getattr(shot, "ground", None) else {}),
                                   **({"emblem": shot.emblem}
                                      if getattr(shot, "emblem", None) else {}))
    if shot.graphic not in (None, "checklist"):
        # **Anything else lands here silently and renders as a checklist.**
        # That is how `bars` first shipped into a tinnitus short: `Grid` and
        # `Steps` were routed by name and every other beat fell through to
        # this line, where `ChecklistShot` unpacked its rows as `(text, ok)`
        # pairs. It happened to raise on a three-tuple; a two-tuple payload
        # would have drawn a wrong beat and said nothing. The landscape beats
        # — `quote`, `stat`, `compare`, `chapter` — lay a content column
        # beside a picture column at 1920 and have no portrait layout, so
        # refusing them is the honest answer, not routing them.
        raise ValueError(
            f"{shot.graphic!r} has no portrait layout — the vertical beats are "
            f"checklist, grid, steps, bars, logos, chapter and diagram")
    return ChecklistShot(*shot.payload, backdrop=shot.backdrop,
                         reveals=shot.reveals, marks=shot.marks,
                         start=shot.start, hold=shot.hold, frame=frame,
                         brand=brand)


def card_cues(shots, total: float) -> list[tuple[float, str]]:
    """The sounds of the shared cards in a Short: chapter cards and reels.

    The long form's grammar, from the same schedules the beats draw from: a
    chapter card's riser stop and hit, its typing (`core/typewriter.py`) and
    the flashback on the way out; a reel's pan whoosh per move and a tick as
    each label lands. Shared by the default path and any caller with its own
    cue list (the quiz), so a card never plays silent.
    """
    from ..core import typewriter
    cues: list[tuple[float, str]] = []
    for sh in shots:
        if sh is None:
            continue
        if sh.clip is not None and sh.payload:
            # The notice card lands on the notification chime, as in long form.
            from ..longform.clip import VideoShot
            from ..longform.meta import is_notice
            if is_notice(sh.payload):
                cues.append((sh.start + VideoShot.NOTICE_IN, "notification"))
        if sh.graphic == "chapter":
            cues += [(sh.start, "chapter_riser"), (sh.start, "impact")]
            cues += typewriter.card_cues(sh.payload, sh.start, sh.hold)
            if sh.start + sh.hold < total - 0.4:
                cues.append((sh.start + sh.hold - 0.20, "title_flashback"))
        elif sh.graphic == "spotlight":
            cues += [(t - 0.10, "pan") for t in (sh.reveals or [])[1:12]]
        elif sh.graphic == "post":
            rv = sh.reveals or []
            if rv:
                cues.append((rv[0] - 0.05, "pan"))
            if len(rv) > 1:
                cues.append((rv[1] + 0.05, "reveal"))
        elif sh.graphic == "blindsign":
            # The card on a pan, a tick per approval, the scanline on a
            # glitch and its landing on a cross (`beats.blindsign`).
            from ..longform.beats.blindsign import sign_times, sweep_span
            rv = sh.reveals or []
            if rv:
                cues.append((rv[0] - 0.05, "pan"))
            if len(rv) > 1:
                cues += [(t, "tick") for t in sign_times(rv[1], len(sh.payload[2]))]
            if len(rv) > 2:
                t0, t1 = sweep_span(rv[2])
                cues += [(t0, "glitch_cut"), (t1 - 0.05, "cross")]
        elif sh.graphic == "honeypot":
            # The buy on a reveal, your sell on a cross against the gate,
            # the creators' sell on a pan (`beats.honeypot`).
            from ..longform.beats.honeypot import gate_times
            gt = gate_times(sh.reveals or [])
            if "buy" in gt:
                cues.append((gt["buy"], "reveal"))
            if "block" in gt:
                cues.append((gt["block"], "cross"))
            if "exempt" in gt:
                cues.append((gt["exempt"] - 0.4, "pan"))
        elif sh.graphic == "reserve":
            # The deposit and the loan on a pan, the interest on a reveal,
            # the blocked line on a cross (`beats.reserve`).
            from ..longform.beats.reserve import flow_times
            ft = flow_times(sh.reveals or [])
            cues += [(ft[k] - 0.05, "pan") for k in ("deposit", "lend") if k in ft]
            if "interest" in ft:
                cues.append((ft["interest"], "reveal"))
            if "block" in ft:
                cues.append((ft["block"], "cross"))
        elif sh.graphic == "ponzi":
            # The first two flows on a pan; the collapse on a cross, or the
            # empty middle's lines on a reveal (`beats.ponzi`).
            from ..longform.beats.ponzi import flow_times as ponzi_times
            mode = sh.payload[0] if sh.payload else "ponzi"
            pt = ponzi_times(sh.reveals or [], mode)
            cues += [(pt[k] - 0.05, "pan") for k in ("first", "second") if k in pt]
            if "third" in pt:
                cues.append((pt["third"], "cross" if mode == "ponzi" else "reveal"))
        elif sh.graphic == "airgap":
            # Each crossing on a pan, the button on a tick (`beats.airgap`).
            rv = sh.reveals or []
            cues += [(t - 0.05, "pan") for i, t in enumerate(rv[:4]) if i != 2]
            if len(rv) > 2:
                cues.append((rv[2] + 0.05, "tick"))
        elif sh.graphic == "breach":
            # The field on a pan, the first wave on a glitch, the verdict
            # on a cross (`beats.breach`).
            rv = sh.reveals or []
            if rv:
                cues.append((rv[0] - 0.05, "pan"))
            if len(rv) > 1:
                cues.append((rv[1] + 0.25, "glitch_cut"))
                cues.append((min(sh.start + sh.hold - 1.0, rv[1] + 6.2), "cross"))
        elif sh.graphic == "tiers":
            # Each card on a tick as it lands in its row (`beats.tiers`).
            from ..longform.beats.tiers import drop_times
            cues += [(t, "tick") for t in drop_times(sh.reveals or [])]
        elif sh.graphic == "diary":
            # The month on a pan, each ringed group on a tick (`beats.diary`).
            rv = sh.reveals or []
            if rv:
                cues.append((rv[0] - 0.05, "pan"))
            cues += [(t + 0.05, "tick") for t in rv[1:]]
        elif sh.graphic == "relay":
            # Each card on a pan, the source's swap on a glitch, the
            # verdict on a cross (`beats.relay`).
            from ..longform.beats.relay import swap_time
            rv = sh.reveals or []
            cues += [(t - 0.05, "pan") for t in rv[:-1]]
            st = swap_time(rv)
            if st is not None:
                cues.append((st, "glitch_cut"))
            if len(rv) > 1:
                cues.append((rv[-1] + 0.1, "cross"))
        elif sh.graphic == "lookalike":
            # Each address on a pan, the matching ends on a reveal tick,
            # the different middle on a cross (`beats.lookalike`).
            rv = sh.reveals or []
            cues += [(t - 0.05, "pan") for t in rv[:2]]
            if len(rv) > 2:
                cues.append((rv[2] + 0.05, "reveal"))
            if len(rv) > 3:
                cues.append((rv[3] + 0.15, "cross"))
        elif sh.graphic == "sweep":
            # The wallet on a pan, the hand-over on a glitch, the empty
            # balance on a cross, a tick per deposit (`beats.sweep`).
            from ..longform.beats.sweep import hand_time, drain_span, deposit_times
            rv = sh.reveals or []
            if rv:
                cues.append((rv[0] - 0.05, "pan"))
            if len(rv) > 1:
                cues.append((hand_time(rv[1]), "glitch_cut"))
            if len(rv) > 2:
                cues.append((drain_span(rv[2])[1] - 0.05, "cross"))
            if len(rv) > 3:
                cues += [(t, "tick") for t in deposit_times(rv[3], len(sh.payload[4]))]
        elif sh.graphic == "mnemonic":
            # Clicks while the coin flips settle, a tick on the checksum, a
            # reveal on the numbers, a pan on the words and an impact when
            # the last word lands (`beats.mnemonic`).
            from ..longform.beats.mnemonic import row_times, settle_span
            rv = sh.reveals or []
            if rv:
                t0, t1 = settle_span(rv[0])
                cues += [(t0 + k * 0.15, "count") for k in range(int((t1 - t0) / 0.15))]
            if len(rv) > 1:
                cues.append((rv[1] + 0.15, "tick"))
            if len(rv) > 2:
                cues.append((rv[2] + 0.05, "reveal"))
            if len(rv) > 3:
                cues.append((rv[3] + 0.05, "pan"))
                cues.append((row_times(rv[3])[-1] + 0.10, "emph"))
        elif sh.graphic == "stake":
            # The block on a pan, a reveal per holder's slice, and an impact
            # as each re-valuation settles (`beats.stake`).
            from ..longform.beats.stake import grow_span
            rv = sh.reveals or []
            nh = len(sh.payload[2])
            if rv:
                cues.append((rv[0] - 0.05, "pan"))
            cues += [(rv[i] + 0.10, "reveal") for i in range(1, min(len(rv), nh + 1))]
            cues += [(grow_span(rv[i])[1] - 0.10, "emph") for i in range(nh + 1, len(rv))]
        elif sh.graphic == "shares":
            # The card on a pan, the split on a reveal, the prices on a tick,
            # the odds on an impact, the outcome on a tick (`beats.shares`).
            from ..longform.beats.shares import settle_time
            rv = sh.reveals or []
            for i, k in enumerate(("pan", "reveal", "tick", "emph")):
                if i < len(rv):
                    cues.append((rv[i] + (0.05 if i else -0.05), k))
            if len(rv) > 4:
                cues.append((settle_time(rv[4]), "tick"))
        elif sh.graphic == "reel":
            from ..longform.beats.reel import sound_cues
            cues += sound_cues(sh)
        elif sh.graphic == "scene":
            from ..longform.beats.scene import Scene
            cues += Scene.clock(sh.payload, sh.reveals, sh.start, sh.hold,
                                sh.marks).cues()
        elif sh.graphic == "chat":
            # A sound per message, the shot's own when it names one
            # (2026-12-03: "use the new sfx for sent message in the chats").
            from ..longform.beats.story import Chat
            own = getattr(sh, "sounds", None) or []
            cues += [(t, own[k] if k < len(own) and own[k] else "drop") for k, t in enumerate(
                     Chat.times(sh.reveals, sh.start, sh.hold, len(sh.payload[0])))]
        elif sh.graphic in ("steps", "logos", "tiles", "grid") and getattr(sh, "sounds", None):
            # A shot's own per-item sounds (`sh.sounds`), as in the long form.
            for k, t in enumerate((sh.reveals or [])[:8]):
                if k < len(sh.sounds) and sh.sounds[k]:
                    cues.append((t, sh.sounds[k]))
        from ..longform.beats.lesson import extra_cues
        cues += extra_cues(sh)
        if getattr(sh, "verdict", None):
            # A whole shot marked wrong or right (`core.verdict`), with its
            # sound on the first stroke (2026-11-23).
            kind = sh.verdict if isinstance(sh.verdict, str) else sh.verdict[0]
            cues.append((sh.start + sh.verdict_at * sh.hold,
                         "verdict_wrong" if kind == "wrong" else "verdict_right"))
    return [(t, k) for t, k in cues if 0.0 <= t < total]


def render_crypto_short(sentences: list, shots: list[Shot], out: Path, *args,
                        animated_emoji: bool = True, emblem: str | None = None,
                        **kw):
    """The vertical cut - see `_render_crypto_short`.

    `animated_emoji` (on by default since 2026-11-06) plays Noto's animation
    for beat icons that have one (`core/emoji_anim.py`); `False` gives the
    static glyphs. No credit line goes with it (2026-11-05).
    """
    from ..core import emblem3d, emoji_anim, screenrec
    screenrec.make_pending()      # scripted screens (`core/screenplay.py`)
    brand = kw.get("brand")
    emblem3d.use_for(getattr(brand, "name", "") or "crypto", Path(out).stem, emblem)
    with emoji_anim.enabled(animated_emoji):
        return _render_crypto_short(sentences, shots, out, *args, **kw)


def _render_crypto_short(sentences: list, shots: list[Shot], out: Path,
                        workdir: Path, voice: str = "mia",
                        gap: "float | list[float]" = 0.34, tail: float = 1.2,
                        font_size: int = 46, y_frac: float = 0.70,
                        emoji: dict[str, str] | None = None,
                        sound: bool = True,
                        # **Every short gets the bed by default now** — the
                        # sentinel resolves to `music.track("night-drift")`, the
                        # same prepared track `render_long` uses, so the pair
                        # from one post sits on one track. Pass `music=None` to
                        # opt a specific short out; a preset name or a path still
                        # work as before.
                        music: "str | Path | None" = _DEFAULT_MUSIC,
                        music_gain: float = 0.85,
                        fps: int = 30,
                        keep_work: bool = False,
                        frame: Frame = VERTICAL,
                        brand: Brand = CRYPTO,
                        # The chapter card's look - "band" (the default since
                        # 2026-10-21, same as the long form) or "type", the
                        # centred typed card. `longform.plan.style_chapters`.
                        chapter_style: str = "band",
                        # The old-film surface, arranged per shot
                        # (`core.filmfx.plan`). False off, a number scales it.
                        film: "bool | float" = True,
                        # Glitch / TV-static on one or two meaningful cuts.
                        special_cuts: "bool | int" = True,
                        mark: "Image.Image | None" = None,
                        roam: bool = False,
                        karaoke: bool = True,
                        # A caller may burn its own subtitles after facecam.
                        burn_captions: bool = True,
                        # The drone channel's trial box-karaoke style, ported
                        # here so a future short can opt in — see
                        # `core.vertical.render_caption_karaoke`'s `box=`/
                        # `upper=` and `FONT_KARAOKE_BOX`. Both default ON
                        # since 2026-09-21 (editor's call: box karaoke on every
                        # short); scripts approved before that pin them False. `karaoke_box` also switches the
                        # caption font from `FONT_CAPTION` to `FONT_KARAOKE_BOX`
                        # for *every* caption in the short, karaoke'd or not —
                        # a mixed-font short (Futura on a one-word caption,
                        # Arial Black everywhere else) would read as a mistake.
                        karaoke_box: bool = True,
                        karaoke_upper: bool = True,
                        # Stills laid over the picture for a window — see
                        # `longform.overlay.ImageOverlay`. A vertical frame has
                        # room above the footage that a landscape one does not,
                        # and a diagram in it is the one way to show an
                        # architecture without giving up the motion underneath.
                        overlays: "list | None" = None,
                        # On-screen headline over the first seconds — see
                        # `longform.overlay.HookOverlay` and shorts.md's "Put
                        # the promise on frame zero". `[brackets]` accent words.
                        hook: "str | None" = None,
                        # An opener variant from `longform.openers` (Counter,
                        # Stamp, Split, Search, Flash). Takes precedence over
                        # `hook=`; see docs/video/shorts.md "Choosing the
                        # opener" for which topic wants which.
                        opener=None,
                        # Fallback reveal time when the redacted word is not
                        # found in the narration. Normally the word is found
                        # and revealed on the frame it is spoken.
                        hook_until: float = 3.0,
                        # Where the hook block sits, as a fraction of the
                        # frame height. `None` keeps `HookOverlay`'s own 0.34,
                        # so every shipped Short is unchanged. For an opening
                        # shot whose faces sit at 30-40% of the height - a
                        # portrait still, which no `clip_ay` can move.
                        hook_centre_y: float | None = None,
                        # **The burned captions stand down while the hook is
                        # on screen.** The hook block and the karaoke line are
                        # independent layers and both used to run from frame
                        # zero, so a Short opened with two blocks of type
                        # saying the same sentence - one at 34% of the height,
                        # one at 70% - plus the watermark, the static bar and
                        # its tear. The editor's note on the neck-tension pair
                        # was that the captions under the hook are distracting
                        # and too much is happening at once, and the long form
                        # reads cleaner in its first seconds for exactly one
                        # reason: it burns no captions at all, so its hook has
                        # the frame to itself. The voice is already speaking
                        # the line the hook is showing; printing it twice buys
                        # nothing. Set False to put them back.
                        hook_mutes_captions: bool = True,
                        # **The opener stays up until the captions come
                        # back** (2026-11-10). Captions resume with the first
                        # sentence that starts after the opener has gone, so
                        # an opener that leaves mid-sentence left the frame
                        # with no type at all for 2-4s - at 4.5-7s, where the
                        # steepest drop sits on 18 of 24 curves. True holds
                        # the opener until just before that sentence. Off by
                        # default so approved cuts render as they did.
                        opener_holds: bool = False,
                        # **The outro's mute is a separate decision from the
                        # opener's, and it was one flag until 2026-09-27.**
                        # Both mutes exist to stop one statement being burned
                        # twice, but only the *hook* is guaranteed to be
                        # showing the spoken line. An `opener=` is not: a
                        # `Search` bar shows a query, a `Counter` shows a
                        # figure, a `Stamp` shows a belief and a verdict -
                        # none of which the narration is reading aloud, so
                        # there is nothing to duplicate and muting only costs
                        # the opening seconds their captions. The outro card,
                        # by contrast, *is* the closing line, always.
                        #
                        # Found on the `musk-effect` Short, which turned the
                        # hook mute off for a `Search` opener and silently
                        # lost the outro's too - so the last four seconds
                        # burned "A POST IS NOT A PURCHASE" under a card
                        # already saying it. `None` means "follow
                        # `hook_mutes_captions`", so every script written
                        # before this is byte-identical.
                        outro_mutes_captions: bool | None = None,
                        # **The closing statement, in the opener's own type.**
                        # A Short used to land its last line on `ChapterCard`,
                        # which is the long form's chapter slate: a hairline
                        # rule over a flat brand panel, in the body face. Next
                        # to an opener built from Arial Black, a dark band, a
                        # brand pill and a slam it reads, in the editor's words,
                        # "very old and ugly" - the first and last thing a
                        # viewer sees were drawn by two different videos. This
                        # is the same `HookOverlay`, centred, held to the end
                        # (`leave=False`) over real footage instead of a
                        # panel, so the piece opens and closes in one voice.
                        # `[brackets]` put the pill on the word that matters.
                        outro: "str | None" = None,
                        logo_hold: float = 13.0,
                        # --- extension points, for a format this file does not
                        # know about. All three default to exactly what this
                        # function has always done, so nothing shipped moves.
                        #
                        # They exist because the quiz format needs a beat with
                        # its own layout, its own reveal arithmetic and its own
                        # sound, and every other way of getting that was worse:
                        # a second copy of this pipeline would have duplicated
                        # the narration, caption, karaoke, watermark and bed
                        # path that both channels already share (the mistake
                        # the publish skill exists to have stopped), and
                        # teaching this file about quizzes would have put a
                        # third format's timing rules inside the crypto build.
                        factory=None,
                        plan_graphics=None,
                        cues=None,
                        # Lower this and every scripted gap at or above it
                        # becomes a *guaranteed* silence in the concat rather
                        # than a request `_pad_pause` can only honour where the
                        # model already left a pause. See `_run_groups`. Prose
                        # wants the default; a list of discrete items does not.
                        run_break=None,
                        # A forced pause *inside* one sentence rather than
                        # between two — keyed by the flat chunk index
                        # `build_narration_aligned` walks `sentences` in, same
                        # indexing `captions` comes back with. For where even
                        # `run_break` is the wrong tool: splitting a chunk into
                        # its own sentence to get a guaranteed gap changes how
                        # the model reads it (a quiz's lettered option was the
                        # case this was built for, and tried repeatedly — see
                        # `LETTER_SPOKEN` in `quiz.build` for why none of
                        # those attempts held), and this buys the pause without
                        # that cost.
                        chunk_pad=None,
                        # Audio a caller already synthesised and shaped
                        # itself — keyed by sentence index, only used where
                        # that sentence is alone in its own run. General
                        # capability, currently unused by any shipped format.
                        precomputed=None,
                        # The bed's loudness target. `music_gain` cannot do
                        # this job — it is applied *before* `loudnorm` in
                        # `render_bed`, which then normalises the result back
                        # to `BED_LUFS` and undoes most of it. To actually put
                        # a bed further under the voice, move the target.
                        music_lufs=None,
                        # Sound examples under the voice, no pause for them
                        # (`samples.cues(under=)`).
                        samples_under: bool = False) -> tuple[Path, float]:
    """One short, end to end.

    `gap` is tighter than the drone quotes' 0.65. A quote wants air between
    lines; an explainer with a thirty-second budget does not, and the pauses
    are what a viewer scrolls away during. Pass a list to buy one beat more
    room than the others — a checklist needs the silence after its last option
    for the verdicts to land in.

    **`music` is the same argument `render_long` takes** — a `core.music`
    preset name, a path to a track, or None. Long form has had a bed since it
    was built and the shorts never did, which was a gap rather than a decision:
    both tinnitus short skills recorded it as "requested and not yet built".
    The editor's call is that every short gets one from here on.

    It matters more here than in long form, not less. A short opens with no
    lead-in silence and is judged in its first second; forty seconds of a
    synthesised voice over silence sounds like a voice memo, and the bed is
    most of what makes it sound produced. It also covers the written pauses —
    which is the point of the sidechain rather than a static mix, since the
    pauses are now deliberate and long.
    """
    workdir.mkdir(parents=True, exist_ok=True)
    from ..longform.plan import style_chapters
    style_chapters(shots, chapter_style)
    track, captions, total = build_narration_aligned(
        [list(s) for s in sentences], workdir, gap=gap, tail=tail,
        **({} if run_break is None else {"run_break": run_break}),
        **({} if chunk_pad is None else {"chunk_pad": chunk_pad}),
        **({} if precomputed is None else {"precomputed": precomputed}),
        **profile_args(voice))

    spans = sentence_spans(sentences, captions)
    # **`None` holds the shot before it across a sentence**, as in the long
    # form (2026-11-23): a Short cut from a long form's chapters keeps its
    # pictures held where the long form held them. `owner[i]` is the shot
    # sentence `i` is under; `shots` from here is the shots actually shown.
    owner, kept, kspans = [], [], []
    for sh, sp in zip(shots, spans):
        if sh is None:
            if not kept:
                raise ValueError("the first shot of a Short cannot be None")
            kspans[-1] = (kspans[-1][0], sp[1])
        else:
            kept.append(sh)
            kspans.append(sp)
        owner.append(len(kept) - 1)
    shots, spans = kept, kspans
    groups = [[i for i, o in enumerate(owner) if o == k] for k in range(len(shots))]
    plan_shots(shots, spans)

    # Close the inter-sentence gaps: a shot's span ends at its last caption, so
    # the silence after it belonged to no shot and `render_shots` fell through
    # to the next one at f=0. Extending each shot to where the next begins keeps
    # the picture on screen through the pause, which is also what makes room for
    # a checklist's verdicts to land after its last option is spoken.
    for a, b in zip(shots, shots[1:]):
        a.hold = max(a.hold, b.start - a.start)
    shots[-1].hold = max(shots[-1].hold, total - shots[-1].start)
    # A screen that arrives before its line (`Shot.lead_in`), as in the
    # long form (`longform.plan.lay_out`).
    for a, b in zip(shots, shots[1:]):
        early = float(getattr(b, "lead_in", 0) or 0)
        if early > 0:
            new = max(a.start + 0.5, b.start - early)
            b.hold += b.start - new
            b.start = new
            a.hold = new - a.start

    first_cap, ci = [], 0
    for sent in sentences:
        first_cap.append(ci)
        ci += len(sent)
    for sh, group in zip(shots, groups):
        # `quiz` is the quiz format's own graphic sentinel, not a beat in
        # `longform.beats.BEATS` — its reveals, marks and cues are all
        # precomputed once in `quiz.build.render_quiz_short`'s `plan()`
        # closure and copied onto every shot before this ever runs, so
        # nothing below applies. Routing it into `item_count` raised
        # unconditionally, on every quiz render, the moment `item_count`
        # replaced the old `len(sh.payload[0])` shortcut that quiz shots
        # (harmlessly) also happened to satisfy.
        # `truthdare` is the same kind of sentinel, for
        # `quiz.truthdare.render_truth_dare_short`.
        if sh.graphic and sh.graphic not in ("quiz", "truthdare"):
            starts = [captions[first_cap[si] + k].start
                      for si in group for k in range(len(sentences[si]))]
            # **`item_count` knows the shapes `len(payload[0])` does not.**
            # That shortcut holds for every list beat, where payload[0] is the
            # items — and breaks on `dial`, whose reveal count depends on
            # whether a needle was asked for (one for a bare scale, two for a
            # scale plus a needle) rather than on the length of its band list.
            #
            # It also quietly corrects `chapter`, which has always been given
            # `len(payload[0])` reveals — and whose `payload[0]` is a *string*,
            # so a nine-character card asked for nine. Harmless, because
            # `ChapterCard` settles as one block and never reads `reveals`,
            # but it is the same class of bug as routing an unknown beat to
            # the checklist: a number that means nothing, computed anyway.
            from ..longform.beats import item_count
            n = item_count(sh.graphic, sh.payload)
            # Options appear on the caption starts of their own sentence, so a
            # line arrives exactly as it is spoken. Even fractions of the shot
            # look synced until you watch it, and then every item is a beat
            # early or late. One caption per item and this needs no tuning.
            if sh.reveals is None:
                from ..longform.plan import reveal_times
                reveal_times(sh, starts, n)
            if sh.graphic == "scene" and sh.marks is None:
                sh.marks = [captions[first_cap[si] + k].speech_end
                            for si in group for k in range(len(sentences[si]))]
            if (sh.graphic == "bars" and sh.marks is None and len(sh.payload) > 2
                    and (sh.payload[2] or {}).get("pointer")):
                sh.marks = list(starts)
            # **Only a checklist has verdicts.** `grid` and `steps` draw no
            # marks, and giving them a `marks` list does not just waste work —
            # `_cues` reads the same list to place the cross and tick sounds, so
            # a grid would have ticked audibly while nothing was drawn.
            # **`logos` carries verdicts too, and it was silently missing
            # them.** The marks were only ever computed for `checklist`, so the
            # tick and cross badges rendered correctly in an isolated draw and
            # never once appeared in a built short — `marks` stayed None and
            # `Beat.marked` returns -1 for every item. Exactly the failure
            # class this file's own comment above warns about, arrived at from
            # the other direction: a beat that *should* have marks and does
            # not. Only when the items actually carry a verdict, because a
            # logo lineup with no third element is a plain lineup.
            if (sh.graphic == "logos" and sh.marks is None
                    and any(len(it) > 2 and it[2] is not None
                            for it in sh.payload[0])):
                sh.marks = _mark_times(starts[-1], sh.start + sh.hold, n)
            if sh.graphic == "checklist" and sh.marks is None:
                # `flow` is the payload's optional third element. With it, each
                # verdict lands just after the word that earns it, because the
                # narration is already saying "not the graphics cards" — holding
                # the cross back four seconds then puts the picture behind the
                # voice. Without it the two-phase payoff applies: the options
                # sit unmarked and the verdicts land together in the pause.
                flow = len(sh.payload) > 2 and bool(sh.payload[2])
                sh.marks = ([r + FLOW_LAG for r in sh.reveals] if flow else
                            _mark_times(starts[-1], sh.start + sh.hold, n))

    # The post-hook runs *after* the block above rather than instead of it, so
    # a format that adds one beat does not have to re-derive the timings of
    # every beat it did not add. It sees shots that already carry their spans
    # and the measured captions, and overwrites only what is its own.
    if plan_graphics is not None:
        plan_graphics(shots, sentences, captions)

    # **Cut, do not dissolve, between a drawn beat and a video clip.** The
    # shorts' "always dissolve" is a rule about photographs and it survives for
    # them: the piece is one continuous argument and a hard cut every five
    # seconds fights the voice. A clip is different in kind. It is full-bleed
    # and already moving, so a half-second dissolve puts the beat's type over
    # travelling footage, and a viewer reads type sliding across a moving
    # picture as a rendering fault rather than as a transition — the same
    # reason long form cuts between its own drawn beats. Applies in both
    # directions and only where a clip is involved, so a beat still dissolves
    # into a photograph exactly as it always has.
    #
    # This cannot change the shipped shorts: neither of them contains a clip,
    # so the condition never fires and they stay byte-reproducible.
    for a, b in zip(shots, shots[1:]):
        if a.xfade is None and ((a.graphic and b.clip is not None)
                                or (a.clip is not None and b.graphic)):
            a.xfade = 0.0

    # A reel entered or left through a card joins the clip beside it.
    from ..longform.beats.reel import link_reels
    link_reels(shots)

    if special_cuts:
        # One or two glitch / TV-static cuts where the cut means something
        # (`transitions.plan_special`). One line per shot: the first sentence
        # it is under.
        from ..core import transitions as _tr
        lines = [_tr.sentence_text(sentences[g[0]]) for g in groups]
        n = None if special_cuts is True else int(special_cuts)
        for t, mode, why in _tr.plan_special(shots, lines, total, short=True,
                                             budget=n):
            print(f"special cut: {mode} at {t:.1f}s ({why})")

    line = caption_line(shots, y_frac, frame=frame)

    # One caption font for the whole short, box style or not — a caption that
    # falls through to the plain-PNG path (a set-piece word, an emoji line, or
    # a single-word caption) has to match whatever the karaoke'd lines are
    # using, or the short reads as two different videos stitched together.
    cap_font_path = FONT_KARAOKE_BOX if karaoke_box else FONT_CAPTION
    cap_font_index = FONT_KARAOKE_BOX_INDEX if karaoke_box else FONT_CAPTION_INDEX

    pngs, ci = [], 0
    for si, sent in enumerate(sentences):
        sh = shots[owner[si]]
        for _ in sent:
            c = captions[ci]
            ci += 1
            # **A drawn beat carries no captions.** Its items already are the
            # type, set larger and in the middle of the frame, so a caption
            # underneath restates the line being read at that exact moment —
            # the viewer gets the same words twice in two places and neither
            # one is where the eye should be. The voice still speaks them and
            # the caption timings still drive `reveals`; only the burn goes.
            if not burn_captions or sh.graphic or not c.text.strip():
                pngs.append(None)
                continue
            p = workdir / f"cap{len(pngs):02d}.png"
            text = c.text.upper() if karaoke_upper else c.text
            # bg_luma is irrelevant here: stroke=4 selects the white-ink,
            # black-border treatment, the only one that survives type on a photo.
            render_text_png(text, p, size=font_size, bg_luma=0.0,
                            font_path=cap_font_path, font_index=cap_font_index,
                            y_frac=line, stroke=4, max_w=SHORT_CAPTION_MAX_W,
                            frame=frame)
            if emoji and c.text in emoji:
                add_caption_emoji(p, text, emoji[c.text], font_size,
                                  line, cap_font_path, cap_font_index,
                                  frame=frame)
            pngs.append(p)

    if karaoke:
        sprites = _karaoke_sprites(pngs, captions, workdir, font_size, line,
                                   frame, brand, emoji,
                                   font_path=cap_font_path,
                                   font_index=cap_font_index,
                                   box=karaoke_box, upper=karaoke_upper)
    else:
        sprites = [s for s in
                   (caption_sprite(p, *caption_window(c))
                    for p, c in zip(pngs, captions) if p is not None)
                   if s is not None]

    # `roam` moves the watermark between two anchors instead of pinning it to
    # one — see `shots.roam_anchors` for why. The anchors need the mark itself
    # to place the lower-right one, so a site whose mark is built at render time
    # has to have passed it in; the default logo is resolved here for the rest.
    # Any brand but crypto's brings its own mark: the fallback below is
    # thecrypto.wiki's logo, which an OktAI Short stamped until 2026-11-21.
    # A brand with `watermark=False` gets none at all.
    if mark is None and brand is not CRYPTO:
        mark = brand.mark(int(frame.logo_w * brand.mark_scale))
    anchors = None
    if roam and brand.watermark:
        m = mark if mark is not None else logo_mark(frame.logo_w)
        if m is not None:
            anchors = roam_anchors(m, frame)

    hook_ov = None
    if opener is not None:
        # An opener variant (`longform.openers`) stands in for the redacted
        # hook and behaves identically from here on - same `.draw`, `.cues()`
        # and `.end`, so the caption muting and the sound mix below need no
        # special case.
        hook_ov = opener.build(frame, brand, captions)
        overlays = [hook_ov, *(overlays or [])]
    elif hook:
        from ..longform.overlay import HookOverlay
        reveal = hook_reveal_time(hook, captions, fallback=hook_until)
        hook_ov = HookOverlay(hook, reveal_at=reveal, frame=frame,
                              accent=brand.primary, centre_y=hook_centre_y)
        overlays = [hook_ov, *(overlays or [])]
    if hook_ov is not None:
        if hook_mutes_captions:
            # **Resume on a sentence boundary, never mid-sentence.** The first
            # version filtered per sprite - `sp.start >= hook_ov.end` - and
            # with karaoke every *word* is its own sprite, so a sentence that
            # began under the hook came back for its last second or two: the
            # viewer got the tail of a line whose beginning they never saw.
            # The editor's note: "then show them at the end of the sentence for
            # a second... always start with the next sentence so we see the
            # whole thing." So the boundary is the first sentence that starts
            # after the hook has gone, and everything before it is muted
            # whole.
            if opener_holds:
                was = hook_ov.end
                settle_opener(hook_ov, [a for a, _ in spans])
                if abs(hook_ov.end - was) > 1e-3:
                    print(f"opener: leaves at {hook_ov.end:.1f}s, not "
                          f"{was:.1f}s - no bare frame before the captions")
            resume = next((a for a, _ in spans if a >= hook_ov.end - 1e-3), None)
            if resume is None:
                resume = float("inf")      # the hook outlives the narration
            # A sentence that is over before a late-entering opener
            # (`enter_word`) keeps its captions - nothing is on screen yet.
            before = [(a, b) for a, b in spans
                      if b <= getattr(hook_ov, "start", 0.0) + 1e-3]
            kept = [sp for sp in sprites if sp.start >= resume - 1e-3
                    or any(a - 1e-3 <= sp.start < b for a, b in before)]
            dropped = len(sprites) - len(kept)
            if dropped:
                print(f"hook: {dropped} caption sprite(s) muted; captions "
                      f"resume with the sentence at {resume:.1f}s "
                      f"(hook clears at {hook_ov.end:.1f}s)")
            sprites = kept

    outro_ov = None
    if outro:
        from ..longform.overlay import HookOverlay
        # It belongs to the last sentence: the card lands as that line starts
        # and never leaves, so the final frame is the statement over moving
        # footage. A Short that ends on an empty frame cannot loop into its
        # own first frame, which is the whole retention argument for a cold
        # close (`narration.md`).
        # The card belongs to the whole last *sentence*, not to its final
        # caption chunk - a closing line long enough to split into two chunks
        # would otherwise burn its first half under the card. Same boundary
        # rule as the hook.
        at = max(0.0, spans[-1][0] - 0.15)
        # The pill lands on the frame the voice says the word, exactly as the
        # opener's does - searched inside the outro's own span, so an earlier
        # mention of the same word cannot steal the cue. A fixed delay was
        # tried first and drifts off the line by half a second either way.
        rev = 0.0
        if "[" in outro:
            rev = max(0.35, hook_reveal_time(outro, captions, fallback=at + 1.2,
                                             earliest=at, latest=1e9) - at)
        outro_ov = HookOverlay(outro, frame=frame, accent=brand.primary,
                               start_at=at, leave=False, reveal_at=rev,
                               centre_y=0.5, punch=False, hold=0.0)
        overlays = [*(overlays or []), outro_ov]
        mute_outro = (hook_mutes_captions if outro_mutes_captions is None
                      else outro_mutes_captions)
        if mute_outro:
            # Same rule as the hook: one statement on screen at a time, and
            # the whole sentence goes, not the part that overlaps. The card
            # *is* the closing line, so burning it underneath as well is the
            # duplication the opener already dropped.
            sprites = [sp for sp in sprites if sp.start < at]

    underlays = []
    if film:
        # **Under the captions and the watermark**, not just under the other
        # overlays: grain over the karaoke words made them fizz.
        from ..core.filmfx import FilmOverlay
        underlays = [FilmOverlay(shots, total,
                                 strength=1.0 if film is True else float(film),
                                 fps=fps)]

    picture = render_shots(workdir / "picture.mp4", shots, total,
                           fps=fps, captions=sprites, frame=frame,
                           factory=(factory if factory is not None else
                                    lambda sh, fr: _short_factory(sh, fr, brand)),
                           mark=mark, brand=brand,
                           logo_anchors=anchors, logo_hold=logo_hold,
                           overlays=overlays, underlays=underlays)

    # A mark that lands silently is a graphic; one that lands with a sound is an
    # event. The cues come from the same list that drives the drawing, so they
    # cannot drift apart.
    if sound and cues is not None:
        # A caller's own cue list (the quiz) still gets the chapter cards' and
        # reels' sounds - they are drawn the same way whoever builds the shot.
        cue_list = cues(shots) + card_cues(shots, total)
        if cue_list:
            track = sfx.mix(track, workdir / "track-sfx.wav", cue_list,
                            kit=brand.name)
    elif sound:
        # The verdict is the item's **last** element whatever the beat: a
        # checklist row is `(text, ok)` and a logo tile is `(slug, label, ok)`,
        # and unpacking a fixed shape here would have raised on the second one.
        cues = [(t, "tick" if item[-1] else "cross")
                # A scene's marks are where its captions' voice ends, not verdicts.
                for sh in shots if sh.graphic and sh.graphic not in ("scene", "bars")
                and sh.marks
                for t, item in zip(sh.marks, sh.payload[0])
                if item[-1] is not None]
        cues += card_cues(shots, total)
        if cues:
            track = sfx.mix(track, workdir / "track-sfx.wav", cues,
                            kit=brand.name)

    # Sound samples a beat names (`core/samples.py`), in the pause after each
    # is spoken - and the bed dips under them below.
    sample_cues = (samples.cues(shots, [c.start for c in captions], total,
                                under=samples_under)
                   if sound else [])
    if sample_cues:
        track = sfx.mix(track, workdir / "track-samples.wav", sample_cues,
                        kit=brand.name)

    if sound and (hook_ov is not None or outro_ov is not None):
        cues = [c for ov in (hook_ov, outro_ov) if ov is not None
                for c in ov.cues()]
        # The hook is where the kits differ most: thecrypto.wiki's opener slams
        # and glitches, and tinnitushelp.me's must not. See `core/sfx.py`.
        track = sfx.mix(track, workdir / "track-hook.wav", cues,
                        kit=brand.name)

    # **The bed, sidechained under the voice** — the same path `render_long`
    # uses, so a long video and the Short from the same post sit on the same
    # track at the same relative level rather than being mixed twice by hand.
    if music is _DEFAULT_MUSIC:
        from ..core import music as music_mod
        music = music_mod.track("night-drift")
    if music:
        from ..longform import audio as audio_mod
        from ..core import music as music_mod
        if isinstance(music, str) and music in music_mod.PRESETS:
            src = music_mod.write(workdir / "bed-src.wav", total + 4, music)
        else:
            src = Path(music)
        bed = audio_mod.render_bed(src, workdir / "bed.wav", total,
                                   gain=music_gain,
                                   **({} if music_lufs is None
                                      else {"lufs": music_lufs}))
        if sample_cues:
            bed = audio_mod.dip(bed, workdir / "bed-dip.wav",
                                samples.windows(sample_cues))
        track = audio_mod.mix_voice_over_bed(bed, track, workdir / "mix.wav",
                                             total)

    subprocess.run(
        ["ffmpeg", "-v", "error", "-y", "-i", str(picture), "-i", str(track),
         "-map", "0:v", "-map", "1:a",
         "-c:v", "libx264", "-crf", "18", "-preset", "slow",
         "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k",
         "-shortest", "-movflags", "+faststart", str(out)],
        check=True, capture_output=True)

    # Scratch. Intermediates only - narration and bed WAVs, the silent picture
    # pass, per-shot PNGs. Deleted on success so a run leaves only what ships;
    # a failed run keeps everything needed to debug it. Set keep_work=True while
    # iterating on a cut.
    if not keep_work:
        shutil.rmtree(workdir, ignore_errors=True)

    return out, total


SPEAK_LAST = 0.95       # room left for the final option to actually be read
MARK_TAIL = 0.30        # the tick is on screen this long before the dissolve
MARK_STEP = 0.30        # between verdicts, when there is room for it


# Spoken numbers against written ones, so `[30 seconds]` still finds its
# reveal when the narration's caption reads "thirty". Without this the match
# fails silently and the bar wipes on the fallback instead of on the word -
# which is invisible in review and obvious in the render.
_NUMBER_WORDS = {
    "0": "zero", "1": "one", "2": "two", "3": "three", "4": "four",
    "5": "five", "6": "six", "7": "seven", "8": "eight", "9": "nine",
    "10": "ten", "11": "eleven", "12": "twelve", "15": "fifteen",
    "20": "twenty", "30": "thirty", "40": "forty", "50": "fifty",
    "60": "sixty", "100": "hundred",
}


def hook_reveal_time(hook: str, captions: list, fallback: float = 3.0,
                     earliest: float = 1.2, latest: float = 4.2) -> float:
    """When the narration says the hook's first `[bracketed]` word.

    Finds the first caption word (from `earliest` on) matching it, ignoring
    case and punctuation, and returns that word's start from `_word_spans`.
    Falls back to `fallback` if the word is never spoken in the window - which
    is a script note: the redacted word should be *said* in sentence 2.

    **`latest` is 4.2s, down from 7.0.** The gap was supposed to close *at*
    the ~5s cliff and in practice that is where the waiting became the thing
    the viewer noticed: on the neck-tension Short the word landed at 5.3s and
    the note back was that we are just waiting for a reveal. A curiosity gap
    is a promise that something is coming, and three seconds is long enough
    to make it - past that the opener is spending retention rather than
    buying it. A word spoken later than this now reports and reveals on the
    fallback, which is the writer's cue to move it earlier in sentence 2.
    """
    import re
    m = re.search(r"\[([^\]]+)\]", hook)
    if not m:
        return fallback
    key = re.sub(r"[^a-z0-9]", "", m.group(1).split()[0].lower())
    keys = {key, _NUMBER_WORDS.get(key, key)}
    for c in captions:
        for w, (t0, _t1) in zip(c.text.split(),
                                 _word_spans(c.text, c.start, c.end, c.speech_end)):
            if t0 >= earliest and re.sub(r"[^a-z0-9]", "", w.lower()) in keys:
                if t0 <= latest:
                    return t0
                print(f"hook: '{key}' is spoken at {t0:.1f}s, past {latest:.0f}s "
                      f"- revealing at {fallback:.1f}s instead. Say it in sentence 2.")
                return fallback
    print(f"hook: '{key}' is never spoken after {earliest:.1f}s - revealing at "
          f"{fallback:.1f}s. Put the hidden word in sentence 2.")
    return fallback


def _word_spans(text: str, start: float, end: float,
                speech: float) -> list[tuple[float, float]]:
    """One time slice per word of `text`, inside its caption's span.

    **The words are not separately aligned, and they do not need to be.** The
    chunk boundaries out of `align_chunks` are real DTW-derived timestamps, and
    a caption chunk is three to six words long — so a proportional split inside
    a span that is already correct at both ends never drifts more than a
    syllable, which at 30fps is invisible. Aligning per word would mean
    synthesising every word of the script alone as a timing reference, roughly
    a tenfold increase in synthesis for an accuracy nobody can see.

    Duration is apportioned by `len(word) + 1` — character count is a decent
    proxy for how long a word takes to say, and the `+1` charges every word for
    the gap that follows it, which stops a run of two-letter words racing.

    `speech` is where the voice actually stops. A caption is held until the
    next one starts, so its `end` includes the inter-sentence silence — riding
    the highlight through that silence would leave the last word lit while
    nothing is being said, and worse, would slow the highlight to a crawl right
    where the sentence lands.
    """
    words = text.split()
    if not words:
        return []
    stop = max(min(speech, end), start + 0.05)
    weights = [len(w) + 1 for w in words]
    total = sum(weights)
    spans, t = [], start
    for i, wgt in enumerate(weights):
        nxt = start + (stop - start) * sum(weights[:i + 1]) / total
        spans.append((t, nxt if i < len(words) - 1 else end))
        t = nxt
    return spans


def _karaoke_sprites(pngs, captions, workdir: Path, font_size: int,
                     line: float, frame: Frame, brand: Brand,
                     emoji: "dict[str, str] | None",
                     font_path: str = FONT_CAPTION,
                     font_index: int = FONT_CAPTION_INDEX,
                     box: bool = False, upper: bool = False):
    """Per-word caption sprites: the phrase held, the spoken word lit.

    Emits one sprite per *word* rather than per caption, each rendered from
    the same measured layout so nothing moves between them — see
    `render_caption_karaoke`. A caption that draws nothing (a drawn beat, or
    an empty caption) still contributes nothing here.

    The plain PNG rendered upstream is reused as the sprite for anything with
    no words to light, and thrown away otherwise; rendering it first keeps the
    "is there a caption at all" decision in one place.

    `font_path`/`font_index` default to this channel's usual Futura; the
    caller passes `FONT_KARAOKE_BOX` alongside `box=True` for the drone
    channel's trial pill style, so the two never drift apart (a box in Futura
    or Arial Black with no box are not styles anyone asked for). `upper`
    matches — see `render_crypto_short`'s `karaoke_box`/`karaoke_upper`.
    """
    from .shots import CAP_IN, CAP_OUT, caption_sprite

    sprites = []
    for i, (p, c) in enumerate(zip(pngs, captions)):
        if p is None:
            continue
        # **`c.speech_end`, never `c.end`.** `Caption.end` is stretched to the
        # *next* caption's start by the hold-until-next rule, so on anything
        # but the last chunk of a run-on sentence `end` already equals the
        # next caption's start — which made the old computation here a no-op
        # that always fell back to the stretched value. Apportioning word
        # spans across a window that includes the following silence pushes
        # every highlight late, worse the shorter the sentence and the longer
        # its trailing gap — measured as a visible lag on this channel's
        # captions. `speech_end` is set once, before the stretch, and is
        # never touched again.
        speech = c.speech_end
        # Show the line while it is spoken and clear it through the
        # between-sentence gap, rather than holding it across the scripted
        # pause — see `caption_window`. Inside a sentence this is a no-op.
        cs, ce = caption_window(c)
        words = c.text.split()
        # An emoji caption keeps the single-PNG treatment: `add_caption_emoji`
        # re-centres the whole line around the glyph, which the per-word
        # layout here does not model, and a mismatch would shunt the type
        # sideways the moment the highlight moved.
        if len(words) < 2 or (emoji and c.text in emoji):
            s = caption_sprite(p, cs, ce)
            if s is not None:
                sprites.append(s)
            continue
        spans = _word_spans(c.text, cs, ce, speech)
        for k, (a, b) in enumerate(spans):
            wp = workdir / f"kar{i:03d}_{k:02d}.png"
            render_caption_karaoke(
                c.text, wp, active=k, size=font_size,
                font_path=font_path, font_index=font_index,
                y_frac=line, stroke=4, max_w=SHORT_CAPTION_MAX_W, frame=frame,
                accent=brand.primary + (255,), box=box, upper=upper)
            # Only the caption's own first and last frames animate; the word
            # frames between them hard-cut, or the phrase pulses per syllable.
            s = caption_sprite(wp, a, b,
                               fade_in=CAP_IN if k == 0 else 0.0,
                               fade_out=(CAP_OUT if k == len(spans) - 1
                                         else 0.0))
            if s is not None:
                sprites.append(s)
    return sprites


def _mark_times(last_start: float, end: float, n: int) -> list[float]:
    """When each verdict lands, inside the pause the checklist bought itself.

    Anchored on the **start** of the last option, not its end. A sentence's
    final caption is deliberately stretched to where the next sentence begins,
    so its `end` is already the end of the shot — anchoring there left exactly
    zero room and the marks were scheduled past the last frame, which is why the
    first build of this beat drew no verdicts at all.

    The tick is held back to 1.7 steps. It is the payoff, and a payoff needs the
    beat before it to be longer than the beats between the things it settles.
    """
    first = last_start + SPEAK_LAST
    room = (end - MARK_TAIL) - first
    step = MARK_STEP if n < 2 else min(MARK_STEP, max(0.10, room / (n - 1 + 0.7)))
    times = [first + i * step for i in range(n - 1)]
    return times + [(times[-1] if times else first) + step * 1.7]
