"""One long-form video, end to end.

The same three-layer order as every other format in this repo — measure the
voice first, cut the picture to it, lay the sound on last — with what only long
form needs: a music bed, transition effects, and a set of artifacts that go up
alongside the MP4.

What is deliberately *not* here is a script generator. The script is the
product; 130 posts of automated scripts is the failure mode both short skills
already name, and long form makes it worse rather than better because three
minutes cannot coast on a good first line.
"""

from __future__ import annotations

import shutil
import subprocess
from pathlib import Path

from ..core import music as music_mod
from ..core import samples, sfx
from ..core import transitions, typewriter
from ..core.brand import Brand
from ..core.frame import LANDSCAPE, Frame
from ..core.vertical import (FONT_CAPTION, FONT_CAPTION_INDEX,
                             add_caption_emoji, render_text_png)
from ..core.voiceover import (CAPTION_MAX_W, build_narration_aligned,
                              profile_args)
from ..crypto.build import sentence_spans
from ..crypto.shots import caption_sprite, render_shots
from . import audio as audio_mod
from . import chrome as chrome_mod
from .beats import Checklist, item_count, make_beat
from .meta import Meta, write_srt
from .overlay import (CinematicTitle, ClipOverlay, Coda, Emphasis, EndCard,
                      TitleOverlay, TvOff)
from .plan import (Section, flatten, lay_out, mark_times, reveal_times,
                   style_chapters)
from .thumb import render_thumb



SUBTITLE_SIZE = 44      # px at 1080p: read on a phone, not shouted
SUBTITLE_Y = 0.915      # centre of the line, as a share of the height


def render_long(sections: list[Section], out: Path, workdir: Path, *args,
                animated_emoji: bool = True, emblem: str | None = None,
                **kw) -> dict:
    """Build the video and everything that ships with it - see `_render_long`.

    `animated_emoji` (on by default since 2026-11-06, the editor's note on
    `random-tokens-in-wallet`) plays Noto's animation for any beat icon that
    has one (`core/emoji_anim.py`); `False` gives the static glyphs. It adds
    no credit line to `meta` (the editor's call, 2026-11-05).
    """
    from ..core import emblem3d, emoji_anim, screenrec
    screenrec.make_pending()      # scripted screens (`core/screenplay.py`)
    # The video's 3D emblem: `emblem=` or the brand's pick for this video.
    brand = kw.get("brand") or (args[0] if args else None)
    emblem3d.use_for(getattr(brand, "name", ""), Path(out).stem, emblem)
    with emoji_anim.enabled(animated_emoji):
        return _render_long(sections, out, workdir, *args, **kw)


def _render_long(sections: list[Section], out: Path, workdir: Path,
                brand: Brand, meta: Meta | None = None,
                voice: str = "mia",
                # The prepared `night-drift` track, the same bed every
                # shipped long form and every Short uses. The generated
                # `tension` preset was the default until 2026-11-21 and is
                # retired (`core.music.RETIRED`).
                music: str | Path | None = "night-drift",
                music_gain: float = 1.0,
                # The bed's loudness target, None for `audio.BED_LUFS` (the
                # gain above is normalised away). OktAI sits it 6 dB lower.
                music_lufs: float | None = None,
                # Up for the opening seconds and each chapter's way in.
                music_swell: bool = False,
                push_sound: bool = False,
                callouts: set[str] | None = None,
                # Every line burned at the bottom, in this colour (RGB): the
                # yellow subtitles some YouTubers use (OktAI, the editor's
                # call 2026-11-23: "add subtitles on the bottom following the
                # script ... yellow ... don't make them too big"). None = only
                # `callouts`.
                subtitles: tuple | None = None,
                emoji: dict[str, str] | None = None,
                thumb_image: Path | None = None,
                thumb_headline: str | None = None,
                thumb_accent: str = "red",
                thumb_accent2: str | None = None,
                # Overrides the searched side. The scorer answers "where is the
                # picture empty enough to take type", which a flat studio
                # backdrop can fail on its texture while still reading clean —
                # so the override exists, and using it is a judgement recorded
                # in the script rather than a silent default.
                thumb_side: str | None = None,
                thumb_crop_at: tuple[float, float] | None = None,
                thumb_crop_zoom: float = 1.0,
                thumb_crop_band: str = "middle",
                thumb_shift: float = 0.0,
                # The band-card look on the thumbnail, opt-in for an A/B:
                # `thumb_accent="band"`, a glowing kicker, film grain.
                thumb_kicker: str | None = None,
                thumb_grain: bool = False,
                # The navigation layer: a ticked progress bar along the
                # bottom and "3 of 5" under each chapter card. **Off since
                # 2026-10-02, by the editor's call** - the bar along the bottom
                # was not wanted on these videos, and the A/B `chrome.py`
                # argues for is settled by that rather than by a curve. Pass
                # True to put it back on one video.
                chrome_nav: bool = False,
                # "grid" (the default since 2026-11-13, approved on
                # `what-makes-tinnitus-worse`): the dark ruled card - number
                # and kicker over a hairline, the title typed, corner brackets
                # closing in (`beats.column.ChapterCard.gridcard`). "band" is
                # the 2026-10-21 card, the kicker over a band in the brand
                # colour; "type" the centred typed card.
                chapter_style: str = "grid",
                endcard: Path | None = None, endcard_lead: float = 7.0,
                # A last word after the TV-off: (line, small line), on black
                # with an arrow down, for `coda_hold` seconds (`overlay.Coda`).
                coda: "tuple | None" = None, coda_hold: float = 2.5,
                # The title sequence. `title_at` is the second it starts and
                # turns the whole thing on; `title` defaults to `meta.title`
                # and `title_eyebrow` to the brand's own domain. See
                # `overlay.TitleOverlay` — this supersedes putting the title in
                # a `Shot(payload=)` statement, which is a different device
                # doing a job it was never designed for.
                title_at: float | None = None,
                title: str | None = None,
                title_hold: float = 5.0,
                title_eyebrow: str | None = None,
                # "cinematic" (the default since 2026-10-20): a centred trailer
                # card - `overlay.CinematicTitle`. "lower" brings back the
                # typed lower third, `overlay.TitleOverlay`.
                title_style: str = "glitch",
                # The old-film surface - grain, dust, a light leak, flicker -
                # arranged per shot by `core.filmfx.plan`; on by default since
                # 2026-10-21. False turns it off, a number scales it.
                film: "bool | float" = True,
                # Glitch and TV-static cuts on a few meaningful cuts - a
                # turn, a chapter, a jump in time. `transitions.plan_special`.
                special_cuts: "bool | int" = True,
                # Key words, punched in large as they are spoken, over
                # footage only - once or twice a minute. `overlay.Emphasis`.
                emphasis: "list[str] | None" = None,
                # A quiet bed of the place a clip shows - city, rain, office,
                # servers - under long enough footage shots only. False off,
                # a number scales it. `core/ambience.py`.
                ambience: "bool | float" = True,
                # The redacted opening hook - see `overlay.HookOverlay` and
                # longform.md's "The first five seconds carry information".
                # The `[bracketed]` word is hidden until the voice says it;
                # `hook_until` is the fallback reveal if it is never said.
                hook: str | None = None,
                # An opener variant from `longform.openers`; takes precedence
                # over `hook=`. See docs/video/longform.md.
                opener=None,
                hook_until: float = 3.0,
                sound: bool = True, fps: int = 30,
                # Intermediates are deleted on success. See the note at the end
                # of this function; set True while iterating on a cut.
                keep_work: bool = False,
                # Fix a misread word without a re-render (2026-11-20):
                # {sentence as written: sentence as it should be spoken}, and
                # the finished MP4 whose picture is kept. `tools/revoice.py`.
                revoice: dict | None = None,
                reuse_picture: Path | None = None,
                frame: Frame = LANDSCAPE) -> dict:
    """Build the video and everything that ships with it.

    `music` is a prepared track's name (`core.music.track`), a `core.music`
    preset name, a path to a track, or None. The default is `night-drift`,
    the track the Shorts use, so a pair shares one bed.

    `callouts` is the set of caption texts to burn as a lower third — **not**
    every line. Full burned captions for three minutes fight every drawn beat
    for the same space, and the drawn beats are what buy the runtime. The
    complete transcript still ships, as an SRT that YouTube will index.
    """
    # The thumbnail is drawn last, after the MP4: a clip passed as its image
    # used to fail there, in `cv2.imread`, and cost the sidecar with it.
    if thumb_image is not None and Path(thumb_image).suffix.lower() in (
            ".mp4", ".mov", ".webm"):
        raise ValueError(f"thumb_image must be a still, got {Path(thumb_image).name}"
                         f" - export a frame, or build the cover in thumbs()")
    workdir.mkdir(parents=True, exist_ok=True)
    out.parent.mkdir(parents=True, exist_ok=True)
    callouts = set(callouts or ())

    sentences, shots, gaps = flatten(sections)
    style_chapters(shots, chapter_style)
    track, captions, total = build_narration_aligned(
        [list(s) for s in sentences], workdir, gap=gaps, **profile_args(voice))
    if revoice:
        from .revoice import patch_track
        track = patch_track(track, captions, revoice, workdir, voice)
    if coda:
        # The voice track runs on in silence under the closing card.
        track = _pad(track, workdir / "narration-coda.wav", coda_hold)
        total += coda_hold

    spans = sentence_spans(sentences, captions)
    # A shot cued to a later caption of its sentence starts there; the shot
    # before holds until it (`Shot.cue`).
    ci = 0
    for si, sent in enumerate(sentences):
        sh = shots[si]
        if sh is not None and sh.cue and 0 < sh.cue < len(sent):
            spans[si] = (captions[ci + sh.cue].start, spans[si][1])
        ci += len(sent)
    shots, groups, chapters = lay_out(sections, shots, spans, total)
    # A reel that dives into its last card, or opens out of its first, is
    # joined to the clip beside it here, once the holds are final.
    from .beats.reel import link_reels
    link_reels(shots)
    if special_cuts:
        # A few glitch and TV-static cuts where the cut means something -
        # `transitions.plan_special` has the rules and the budget.
        lines = [transitions.sentence_text(sentences[g[0]]) if g else ""
                 for g in groups]
        n = None if special_cuts is True else int(special_cuts)
        for t, mode, why in transitions.plan_special(shots, lines, total,
                                                     budget=n):
            print(f"special cut: {mode} at {t:.1f}s ({why})")

    # Where each sentence's captions begin, so a beat spanning several
    # sentences can draw its reveals from all of them.
    first_cap, ci = [], 0
    for sent in sentences:
        first_cap.append(ci)
        ci += len(sent)

    # --- time the drawn beats to the voice -------------------------------
    #
    # Reveals come from the caption starts of the sentences the beat covers, so
    # an item appears exactly as it is spoken.
    for sh, group in zip(shots, groups):
        n = item_count(sh.graphic, sh.payload) if sh.graphic else 0
        if not n:
            continue
        skip = sh.cue or 0
        starts = [captions[first_cap[si] + k].start
                  for j, si in enumerate(group)
                  for k in range(skip if j == 0 else 0, len(sentences[si]))]
        reveal_times(sh, starts, n)
        if sh.graphic == "scene" and sh.marks is None:
            # Where each caption's voice stops: `("e", k, off)` in a scene
            # lands on a phrase's last word (2026-12-07: "show 30 days when
            # I say it", the money sound on "profit").
            sh.marks = [captions[first_cap[si] + k].speech_end
                        for j, si in enumerate(group)
                        for k in range(skip if j == 0 else 0, len(sentences[si]))]
        if (sh.graphic == "bars" and sh.marks is None and len(sh.payload) > 2
                and (sh.payload[2] or {}).get("pointer")):
            # A pointer that moves on a phrase reads the caption starts
            # (2026-12-08: "a pointer at the 40s that goes up to the 100%").
            sh.marks = list(starts)
        # `logos` carries optional verdicts on the same two-phase clock. Only
        # when the items actually have one — a plain lineup has no marks and
        # must not get a mark *sound* either.
        if (sh.marks is None and sh.graphic == "logos"
                and any(len(it) > 2 and it[2] is not None
                        for it in sh.payload[0])):
            sh.marks = mark_times(starts[-1], sh.start + sh.hold, n)
        if sh.marks is None and sh.graphic == "checklist":
            # `flow` marks each item as it is spoken, because the narration is
            # already saying "not a court ruling" — the cross confirms the word
            # rather than answering a question posed earlier. Without it the
            # verdicts are held for the pause after the last item, which is the
            # right beat only when the script asks rather than tells.
            flow = len(sh.payload) > 2 and sh.payload[2]
            if flow:
                sh.marks = [t + Checklist.FLOW_LAG for t in sh.reveals]
            else:
                sh.marks = mark_times(starts[-1], sh.start + sh.hold, n)

    # --- the callouts ----------------------------------------------------
    #
    # Two rules, both found on real frames of the first pilot.
    #
    # **A callout must not outlive its own sentence's audio.** Captions are held
    # until the next one starts, so the last chunk of a sentence runs across the
    # silence that follows it. The cap is the sentence's speech end, recoverable
    # as span end minus its gap, except on the final sentence where the span
    # already carries `tail` and no gap.
    #
    # **A drawn beat carries no callout at all**, which is the shorts' rule: the
    # beat's items already *are* the type, set larger and mid-frame, so a line
    # underneath restates what is being read at that moment in a worse place.
    caps: dict[int, float] = {}
    drawn: set[int] = set()
    quiet: set[int] = set()
    for sh, group in zip(shots, groups):
        for si in group:
            if not getattr(sh, "subtitle", True):
                quiet.update(range(first_cap[si], first_cap[si] + len(sentences[si])))
            end = spans[si][1] - (gaps[si] if si < len(sentences) - 1 else 0.0)
            for k in range(len(sentences[si])):
                caps[first_cap[si] + k] = end
                if sh.graphic:
                    drawn.add(first_cap[si] + k)

    pngs = []
    for i, c in enumerate(captions):
        if subtitles and i in quiet:
            pngs.append(None)
            continue
        if subtitles:
            # Subtitles run under everything, drawn beats included: the line
            # sits low, under where a beat's type ends.
            p = workdir / f"sub{len(pngs):03d}.png"
            render_text_png(c.text, p, size=SUBTITLE_SIZE, bg_luma=0.0,
                            font_path=FONT_CAPTION, font_index=FONT_CAPTION_INDEX,
                            y_frac=SUBTITLE_Y, stroke=3,
                            max_w=CAPTION_MAX_W, frame=frame,
                            ink=tuple(subtitles)[:3] + (255,))
            pngs.append(p)
            continue
        if c.text.strip() not in callouts or i in drawn:
            pngs.append(None)
            continue
        p = workdir / f"call{len(pngs):03d}.png"
        # stroke=4 selects the white-ink, black-border treatment — the only one
        # that survives type sitting on a photograph.
        render_text_png(c.text, p, size=54, bg_luma=0.0,
                        font_path=FONT_CAPTION, font_index=FONT_CAPTION_INDEX,
                        y_frac=frame.caption_floor, stroke=4,
                        max_w=CAPTION_MAX_W, frame=frame)
        if emoji and c.text in emoji:
            add_caption_emoji(p, c.text, emoji[c.text], 54,
                              frame.caption_floor, FONT_CAPTION,
                              FONT_CAPTION_INDEX, frame=frame)
        pngs.append(p)

    sprites = [s for s in
               (caption_sprite(p, c.start, min(c.end, caps[i]))
                for i, (p, c) in enumerate(zip(pngs, captions)) if p is not None)
               if s is not None]

    # --- picture ---------------------------------------------------------
    # **Push, not dissolve, and faster.** A cross-dissolve necessarily shows
    # both shots at once, so for a third of a second the outgoing shot's type
    # sits over the incoming picture — read as a fault, not a transition.
    # A push keeps every pixel showing exactly one shot. 0.34 rather than the
    # shorts' 0.45 because a move that travels is legible in less time than a
    # fade that has to reach 50% before it reads as anything.
    hook_ov = ([opener.build(frame, brand, captions)] if opener is not None
               else _hook(hook, hook_until, brand, frame, captions))
    title_ov = _title(title_at, title, title_hold, title_eyebrow,
                      meta, brand, frame, title_style)
    end_ov = _endcard(endcard, endcard_lead, total, frame, brand)
    tv_ov = [TvOff(total - coda_hold if coda else total, frame)]
    if coda:
        tv_ov.append(Coda(total - coda_hold, total, coda[0],
                          coda[1] if len(coda) > 1 else "", frame=frame, brand=brand))
    emph_ov = _emphasis(emphasis, captions, shots, total, brand, frame,
                        avoid=[(o.start - 0.5, o.end + 0.5)
                               for o in title_ov + end_ov])
    film_ov = []
    if film:
        # The old-film surface, placed per shot (`core.filmfx.plan`). An
        # underlay: under the watermark, burned captions and every overlay,
        # so all type stays clean over a textured picture.
        from ..core.filmfx import FilmOverlay
        windows = ([(o.start, o.end, "title") for o in title_ov]
                   + [(o.start, o.end, "end") for o in end_ov])
        film_ov = [FilmOverlay(shots, total, windows,
                               strength=1.0 if film is True else float(film),
                               fps=fps)]

    if reuse_picture is not None:
        from .revoice import reuse
        picture = reuse(Path(reuse_picture), workdir, total)
    else:
        picture = None
    picture = picture or render_shots(
        workdir / "picture.mp4", shots, total, fps=fps, captions=sprites,
        frame=frame, transition="push", xfade=0.34,
        factory=lambda s, fr: make_beat(s, brand, fr),
        # The beats have always taken the brand; the *photographs* did not, and
        # their hairline was drawn in thecrypto.wiki's gold whichever site the
        # video was for. No roaming watermark here: it exists to survive a
        # reposted vertical crop and to defeat corner blindness in a feed, and
        # a 16:9 video is watched in a player, not scrolled past.
        brand=brand,
        mark=brand.mark(int(frame.logo_w * brand.mark_scale)),
        underlays=film_ov,
        overlays=(emph_ov + end_ov
                  + title_ov
                  + _chrome(chrome_nav, chapters, shots, total, brand, frame)
                  + hook_ov
                  # Last, over everything: the video switches off.
                  + tv_ov))

    # --- sound -----------------------------------------------------------
    if sound:
        # **The kit comes from the brand, not from the caller.** Which sounds a
        # site uses is a property of that site's audience - tinnitushelp.me's
        # viewers frequently have hyperacusis, so that kit has no slam, no
        # glitch and no bitcrushing in it (see `core/sfx.py`, `KITS`). Making
        # it an argument would mean every script had to remember; making it the
        # brand's means a script cannot get it wrong. `KITS["crypto"]` is
        # empty, so thecrypto.wiki renders exactly as it always did.
        track = sfx.mix(track, workdir / "track-sfx.wav",
                        _cues(shots, total)
                        + transitions.cues(shots)
                        + (transitions.push_cues(shots) if brand.name == "oktai"
                           and push_sound else [])
                        + [c for h in hook_ov for c in h.cues()]
                        + [c for o in title_ov + end_ov + tv_ov + emph_ov
                           for c in o.cues()],
                        kit=brand.name)
        # Sound samples a beat names, in the pause after each is spoken
        # (`core/samples.py`) - and the bed dips under them below.
        sample_cues = samples.cues(shots, [c.start for c in captions], total)
        if sample_cues:
            track = sfx.mix(track, workdir / "track-samples.wav", sample_cues,
                            kit=brand.name)
    else:
        sample_cues = []

    if music:
        if isinstance(music, str) and music in music_mod.PRESETS:
            src = music_mod.write(workdir / "bed-src.wav", total + 4, music)
        elif isinstance(music, str) and music in music_mod.RETIRED:
            raise ValueError(f"music {music!r} is retired - see core.music.RETIRED")
        elif isinstance(music, str) and not Path(music).suffix:
            src = music_mod.track(music)      # a prepared track by name
        else:
            src = Path(music)
        bed = audio_mod.render_bed(src, workdir / "bed.wav", total,
                                   gain=music_gain,
                                   **({} if music_lufs is None else {"lufs": music_lufs}))
        if music_swell:
            # The opening, until just after the first words, and every
            # chapter's way in (a chapter card or a window the camera dives
            # into).
            first = captions[0].start if captions else 0.0
            wins = [(0.0, first + 1.5)]
            wins += [(sh.start, sh.start + sh.hold) for sh in shots
                     if not sh.window and (
                         (sh.graphic == "chapter" and len(sh.payload) > 2
                          and sh.payload[2] != "headline")
                         or (sh.graphic == "reel" and len(sh.payload) > 2
                             and sh.payload[2]))]
            bed = audio_mod.swell(bed, workdir / "bed-swell.wav", wins)
        if sample_cues:
            bed = audio_mod.dip(bed, workdir / "bed-dip.wav",
                                samples.windows(sample_cues))
        track = audio_mod.mix_voice_over_bed(bed, track, workdir / "mix.wav",
                                             total)

    if sound and ambience:
        # Quiet place-sound under footage that shows a place - restrained by
        # rule, not by taste (`core/ambience.py`).
        from ..core import ambience as ambience_mod
        track = ambience_mod.mix(track, workdir / "mix-ambience.wav", shots,
                                 total, kit=brand.name,
                                 gain=1.0 if ambience is True else float(ambience))

    subprocess.run(
        ["ffmpeg", "-v", "error", "-y", "-i", str(picture), "-i", str(track),
         "-map", "0:v", "-map", "1:a",
         *(["-c:v", "copy"] if reuse_picture is not None else
           ["-c:v", "libx264", "-crf", "18", "-preset", "slow",
            "-pix_fmt", "yuv420p"]),
         "-c:a", "aac", "-b:a", "192k",
         "-shortest", "-movflags", "+faststart", str(out)],
        check=True, capture_output=True)

    # --- what ships with it ----------------------------------------------
    made = {"video": out, "total": total, "chapters": chapters}

    srt = out.with_suffix(".srt")
    write_srt(captions, srt)
    made["srt"] = srt

    if thumb_headline:
        thumb = out.with_name(out.stem + "-thumb.jpg")
        render_thumb(thumb, brand, thumb_headline, image=thumb_image,
                     accent=thumb_accent, accent2=thumb_accent2,
                     side=thumb_side,
                     crop_at=thumb_crop_at, crop_zoom=thumb_crop_zoom,
                     crop_band=thumb_crop_band, shift=thumb_shift,
                     kicker=thumb_kicker, grain=thumb_grain)
        made["thumb"] = thumb

    if meta is not None:
        sidecar = out.with_suffix(".md")
        meta.write(sidecar, chapters, total, out, srt, made.get("thumb"))
        made["meta"] = sidecar

    # --- scratch ----------------------------------------------------------
    # The work directory is intermediates only: raw narration and bed WAVs, the
    # silent picture pass, per-shot PNGs. It runs 130-330 MB per video and
    # nothing in it is needed once the MP4, SRT, thumbnail and sidecar exist.
    # Seven videos had left 937 MB of it sitting on the Desktop.
    #
    # Deleted only on success, and only below `out`'s parent, so a failed render
    # keeps everything needed to debug it. Pass `keep_work=True` when you are
    # iterating on a cut and want the intermediates back without a re-render.
    if not keep_work:
        shutil.rmtree(workdir, ignore_errors=True)

    return made


def _chrome(on: bool, chapters: list[tuple[float, str]], shots, total: float,
            brand: Brand, frame: Frame) -> list:
    """The progress bar and the per-card "n of N", or nothing.

    Built here rather than in the scripts because it is derived entirely from
    what `lay_out` already returned: a script that adds a section gets the
    extra tick and the recounted cards for free, and one that reorders them
    cannot get the pair out of step.

    A video with fewer than the two chapters `meta.MIN_CHAPTERS` expects gets
    no bar at all - a progress rule with no ticks in it is a plain wipe across
    the bottom of the frame that says nothing about structure.
    """
    if not on or len(chapters) < 2:
        return []
    out = [chrome_mod.ProgressBar([t for t, _ in chapters], total, brand,
                                  frame)]
    # The counter belongs to the *cards*, not to the chapter list: the opening
    # section takes `card=False` (see `longform.md`), so its chapter entry has
    # no card on screen to annotate.
    cards = [sh for sh in shots if sh.graphic == "chapter"]
    out += [chrome_mod.ChapterCount(i + 1, len(cards), sh.start, sh.hold,
                                    brand, frame)
            for i, sh in enumerate(cards)]
    return out


def _pad(track: Path, out: Path, secs: float) -> Path:
    """`track` with `secs` of silence on its end."""
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(track), "-af",
                    f"apad=pad_dur={secs}", str(out)], check=True, capture_output=True)
    return out


def _endcard(path: "Path | None", lead: float, total: float,
             frame, brand: Brand) -> list:
    """"THANKS FOR WATCHING", then "LIKE & COMMENT!" - `overlay.EndCard`.

    **No sting and no arrow (2026-10-21).** This used to screen-blend a stock
    subscribe clip whose arrow pointed down and right, toward the side YouTube
    does not put its subscribe element on. Silent: the narration is still
    asking.

    `path` only switches it on; any truthy value does, so every shipped
    script's `endcard=ENDCARD` keeps working without the clip on disk.
    """
    if not path:
        return []
    start = max(0.0, total - lead)
    return [EndCard(start, total, brand, frame=frame)]


def _title(at: "float | None", text: "str | None", hold: float,
           eyebrow: "str | None", meta, brand, frame,
           style: str = "cinematic") -> list:
    """The title sequence, if this build asked for one.

    **Put it on the line that promises the payoff, not on frame one.** The
    format's own rule about the title stamp is unchanged by the new treatment:
    around eight seconds in, the video has already earned the first five
    seconds with a fact, and the title arriving there reads as a title
    sequence rather than as a slate the viewer has to sit through.
    """
    if at is None:
        return []
    line = text or (meta.title if meta is not None else None)
    if not line:
        raise ValueError("title_at was given but there is no title to draw - "
                         "pass `title=` or a `meta` with one")
    if style == "cinematic":
        return [CinematicTitle(line, at, hold, brand, frame=frame,
                               eyebrow=eyebrow)]
    if style == "glitch":
        from .overlay import GlitchTitle
        return [GlitchTitle(line, at, hold, brand, frame=frame, eyebrow=eyebrow)]
    return [TitleOverlay(line, at, hold, brand, frame=frame, eyebrow=eyebrow)]


def _emphasis(words, captions, shots, total: float, brand, frame,
              avoid=()) -> list:
    """An `Emphasis` for each script-chosen key word, where it is spoken.

    Each phrase is found in the captions, in order, case-insensitively, and
    timed by its position inside its caption chunk - the estimate the Shorts'
    karaoke uses. It is **dropped**, with a line in the build log, if it is
    never spoken, if it lands over anything but footage or a photograph (a
    drawn beat, a chapter card) or inside an `avoid` window (the title, the
    end card), or within 20s of the last one: once or twice a minute is the
    device; more is subtitles.
    """
    from .meta import is_disclaimer
    out, used, last = [], 0, -1e9
    for phrase in words or ():
        key = phrase.lower()
        hit = None
        for ci in range(used, len(captions)):
            text = captions[ci].text.lower()
            k = text.find(key)
            if k >= 0:
                c = captions[ci]
                span = max(0.2, c.speech_end - c.start)
                hit = (c.start + span * k / max(1, len(text)), ci)
                break
        if hit is None:
            print(f"emphasis: '{phrase}' is never spoken - skipped")
            continue
        at, used = hit[0], hit[1] + 1
        sh = next((s for s in shots
                   if s is not None and s.start <= at < s.start + s.hold), None)
        line = (sh.payload[1] if sh is not None and sh.payload
                and len(sh.payload) > 1 else "")
        ok_shot = (sh is not None and sh.graphic is None
                   and not (line and is_disclaimer(str(line))))
        if not ok_shot or any(a <= at <= b for a, b in avoid):
            print(f"emphasis: '{phrase}' at {at:.1f}s is over a graphic, "
                  f"the title or the end card - skipped")
            continue
        if at - last < 20.0:
            print(f"emphasis: '{phrase}' at {at:.1f}s is {at - last:.0f}s after "
                  f"the last one - skipped (20s apart)")
            continue
        out.append(Emphasis(phrase, at, brand, frame))
        last = at
    return out


def _hook(text: str | None, fallback: float, brand: Brand, frame,
          captions: list) -> list:
    if not text:
        return []
    from .overlay import HookOverlay
    from ..crypto.build import hook_reveal_time
    reveal = hook_reveal_time(text, captions, fallback=fallback)
    return [HookOverlay(text, reveal_at=reveal, frame=frame,
                        accent=brand.primary, size=84, max_lines=2)]


def _cues(shots, total: float) -> list[tuple[float, str]]:
    """Every sound effect in the piece, from the same data that drives the picture.

    Cues come off the shot list rather than being placed by hand, so picture and
    sound cannot drift apart — the rule the shorts' checklist established, now
    applied to transitions as well as marks.

    The set is deliberately small. A sound on every event is a cartoon; these
    mark what is genuinely structural — a section beginning, an item arriving,
    a verdict landing, and (for the beats that draw a mechanism) the moment the
    mechanism turns: a causal link made, a feedback loop closing, a threshold
    crossed.
    """
    cues: list[tuple[float, str]] = []
    for i, sh in enumerate(shots):
        if sh.graphic == "chapter" and len(sh.payload) > 2 \
                and sh.payload[2] == "headline":
            # A hand-set headline inside a sentence: its key clicks only - a
            # riser and an impact would announce a chapter that is not one.
            cues += typewriter.card_cues(sh.payload, sh.start, sh.hold)
        elif sh.graphic == "chapter":
            # Riser *into* the card, impact *on* it. The riser has to start
            # before the cut it announces, so it is clamped at zero rather than
            # scheduled negative on an opening card.
            # The riser's hard stop lands on the cut - the cue time is its
            # anchor, not its start (`sfx.FILE_SFX`).
            cues.append((sh.start, "chapter_riser"))
            cues.append((sh.start, "impact"))
            # A key click per character as the title types on - the same
            # schedule `ChapterCard` draws from, so no click lands early.
            cues += typewriter.card_cues(sh.payload, sh.start, sh.hold)
            # And a whoosh on the way out, covering the cut back to content —
            # **unless the shot carries a transition that brings its own
            # sound.** A card leaving on a `whip` would otherwise fire this
            # whoosh at `end - 0.18` and the whip's at `end - 0.32`: two of
            # the same sound 0.14s apart, which is a flam rather than a
            # transition. The transition owns the cut when one is set, because
            # its cue is timed to the move it is actually covering.
            #
            # **The editor's cinematic flashback, not the synthesized whoosh**
            # (2026-10-21) - the same exit sound as the opening title, its hit
            # landing in the card's own close (`sfx.FILE_SFX` anchors it).
            end = sh.start + sh.hold
            if end < total - 0.4 and sh.transition not in transitions.CUES:
                cues.append((end - 0.20, "title_flashback"))
        elif sh.graphic == "spotlight":
            # A soft pan as the camera leaves for each framing.
            cues += [(t - 0.10, "pan") for t in (sh.reveals or [])[1:12]]
        elif sh.graphic == "post":
            # The card arriving on a pan, the highlighter on a tick.
            rv = sh.reveals or []
            if rv:
                cues.append((rv[0] - 0.05, "pan"))
            if len(rv) > 1:
                cues.append((rv[1] + 0.05, "reveal"))
        elif sh.graphic == "blindsign":
            # The card on a pan, a tick per approval, the scanline on a
            # glitch and its landing on a cross (`beats.blindsign`).
            from .beats.blindsign import sign_times, sweep_span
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
            from .beats.honeypot import gate_times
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
            from .beats.reserve import flow_times
            ft = flow_times(sh.reveals or [])
            cues += [(ft[k] - 0.05, "pan") for k in ("deposit", "lend") if k in ft]
            if "interest" in ft:
                cues.append((ft["interest"], "reveal"))
            if "block" in ft:
                cues.append((ft["block"], "cross"))
        elif sh.graphic == "ponzi":
            # The first two flows on a pan; the collapse on a cross, or the
            # empty middle's lines on a reveal (`beats.ponzi`).
            from .beats.ponzi import flow_times as ponzi_times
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
            from .beats.tiers import drop_times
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
            from .beats.relay import swap_time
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
            from .beats.sweep import hand_time, drain_span, deposit_times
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
            from .beats.mnemonic import row_times, settle_span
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
            from .beats.stake import grow_span
            rv = sh.reveals or []
            nh = len(sh.payload[2])
            if rv:
                cues.append((rv[0] - 0.05, "pan"))
            cues += [(rv[i] + 0.10, "reveal") for i in range(1, min(len(rv), nh + 1))]
            cues += [(grow_span(rv[i])[1] - 0.10, "emph") for i in range(nh + 1, len(rv))]
        elif sh.graphic == "shares":
            # The card on a pan, the split on a reveal, the prices on a tick,
            # the odds on an impact, the outcome on a tick (`beats.shares`).
            from .beats.shares import settle_time
            rv = sh.reveals or []
            for i, k in enumerate(("pan", "reveal", "tick", "emph")):
                if i < len(rv):
                    cues.append((rv[i] + (0.05 if i else -0.05), k))
            if len(rv) > 4:
                cues.append((settle_time(rv[4]), "tick"))
        elif sh.graphic == "reel":
            # A pan whoosh as the camera leaves for each next card, and the
            # label's tick as it lands (`beats.reel.sound_cues`).
            from .beats.reel import sound_cues
            cues += sound_cues(sh)
        elif sh.graphic == "diagram":
            # Each node lands with its connector, so one cue per reveal marks
            # "and therefore" — `link`, not `reveal`, because a causal step is
            # more than a line of type arriving.
            for t in (sh.reveals or [])[:8]:
                cues.append((t, "link"))
            # `loop=True` (payload[2]): the feedback arrow closes across the
            # closing sentence — one low tone as it lands, near the shot end.
            if len(sh.payload) > 2 and sh.payload[2] and sh.reveals:
                cues.append((sh.start + sh.hold - 0.45, "loop_close"))
        elif sh.graphic == "gauge":
            for t in (sh.reveals or [])[:2]:
                cues.append((t, "reveal"))
            # The marker crosses the threshold partway through the value
            # sentence — `limit` lands at that crossing, not at the reveal.
            frac = float(sh.payload[1]) if len(sh.payload) > 1 else 0.0
            thr = sh.payload[3] if len(sh.payload) > 3 else None
            if (thr is not None and frac > float(thr)
                    and sh.reveals and len(sh.reveals) > 1):
                r1 = sh.reveals[1]
                travel = min(1.5, max(0.5, (sh.start + sh.hold - r1) - 0.16))
                cues.append((r1 + 0.05 + travel * (float(thr) / frac), "limit"))
        if sh.clip is not None and sh.payload and len(sh.payload) > 1:
            # A disclaimer line takes the notice card, which lands on the
            # notification chime (`clip.VideoShot._notice`).
            from .clip import VideoShot
            from .meta import is_notice
            if is_notice(sh.payload):
                cues.append((sh.start + VideoShot.NOTICE_IN, "notification"))
        elif sh.graphic == "checklist" and getattr(sh, "picture", None) is None:
            # The note card types each item in: a key click per character,
            # on the beat's own schedule (`beats.column.note_type_times`).
            from .beats.column import note_type_times
            items = sh.payload[0]
            for i, (text, _) in enumerate(items):
                cues += typewriter.cues(text, note_type_times(
                    items, sh.reveals, sh.start, sh.hold, i))
        elif sh.graphic == "lesson":
            # The card set down; its label with a soft mark for a problem or
            # a fix; a rising pip per counted unit (`beats.lesson`; the
            # editor, 2026-11-23: "try a different layout and some sfx").
            pass                     # in `extra_cues`, below
        elif sh.graphic == "chat":
            from .beats.story import Chat
            own = getattr(sh, "sounds", None) or []
            cues += [(t, own[k] if k < len(own) and own[k] else "drop") for k, t in enumerate(
                     Chat.times(sh.reveals, sh.start, sh.hold, len(sh.payload[0])))]
        elif sh.graphic in ("steps", "logos", "tiles", "ratio", "grid"):
            # A tile or a step set down (the editor, 2026-11-23: "when we
            # drop each step, add sfx which fits the reveal"). A shot may
            # name its own sound per item (`sh.sounds`, 2026-12-02: the
            # trash when he says "empty the trash").
            own = getattr(sh, "sounds", None) or []
            for k, t in enumerate((sh.reveals or [])[:8]):
                cues.append((t, own[k] if k < len(own) and own[k] else "drop"))
        elif sh.graphic == "shelf":
            # The sealed cards set down, then a soft whoosh per card turning.
            from .beats.story import Shelf
            rv = sh.reveals or [sh.start]
            cues.append((rv[0], "drop"))
            r1 = rv[1] if len(rv) > 1 else sh.start + sh.hold * 0.4
            n = len(sh.payload[0])
            step = max(0.25, min(0.55, (sh.start + sh.hold - 0.9 - r1 - Shelf.FLIP)
                                 / max(1, n - 1)))
            cues += [(r1 + step * i + Shelf.FLIP / 2, "pan") for i in range(n)]
        elif sh.graphic == "drop":
            # Each badge landing on the shelf: a thud.
            from .beats.story import Drop
            cues += [(t + Drop.FALL, "thud") for t in (sh.reveals or [])]
        elif sh.graphic == "distill":
            # A soft whoosh as each group's cards meet and its cover forms.
            cues += [(t + 0.7, "pan") for t in (sh.reveals or [])[1:]]
        elif sh.graphic == "behind" and len(sh.payload) > 6 \
                and sh.payload[6] == "warning":
            # The warning: his error sound as the red word lands.
            from .beats.behind import Behind
            r0 = (sh.reveals or [sh.start])[0]
            cues.append((r0 + Behind.ARRIVE, "verdict_wrong"))
        elif sh.graphic == "searchbar":
            # A key click per typed character, as the `Search` opener.
            from .beats.story import Searchbar
            from .openers import Search
            q = Search.as_question(sh.payload[0])
            cues += typewriter.cues(q, [sh.start + x for x in
                                        typewriter.schedule(q, Searchbar.TYPE_AT)])
        elif sh.graphic == "ask":
            if len(sh.payload) < 5 or sh.payload[4]:
                cues.append((min((sh.reveals or [sh.start])[0], sh.start + 0.15), "pop"))
        elif sh.graphic == "scene":
            from .beats.scene import Scene
            cues += Scene.clock(sh.payload, sh.reveals, sh.start, sh.hold,
                                sh.marks).cues()
        elif sh.graphic in ("checklist", "compare", "stat", "quote",
                            "callout", "replicate", "pool"):
            for t in (sh.reveals or [])[:8]:
                cues.append((t, "reveal"))
        from .beats.lesson import extra_cues
        cues += extra_cues(sh)
        if sh.verdict:
            # The editor's mark on a whole shot, with its sound on the first
            # stroke (`core.verdict`; 2026-11-23, "use good sfx").
            kind = sh.verdict if isinstance(sh.verdict, str) else sh.verdict[0]
            from ..core.verdict import landing
            cues.append((sh.start + landing(sh.verdict_at, sh.hold) * sh.hold,
                         "verdict_wrong" if kind == "wrong" else "verdict_right"))
        if sh.graphic in ("checklist", "logos") and sh.marks:
            # The verdict is the item's **last** element whatever the beat: a
            # checklist row is `(text, ok)` and a logo tile is
            # `(slug, label, ok)`, so unpacking a fixed shape raises on one of
            # them.
            for t, item in zip(sh.marks, sh.payload[0]):
                if item[-1] is not None:
                    cues.append((t, "tick" if item[-1] else "cross"))
    return [(t, k) for t, k in cues if 0.0 <= t < total]
