"""Meme reactions from his own take, cut in after a line (2026-12-01).

The channel's meme rule (`docs/video/projects/oktai.md`, "Memes"): his face
plays a known format - the deadpan stare with a punch-in, the slow look at
the lens - right after the line that sets it up, for about two seconds, never
over a spoken word. The script gives that line a written pause as long as the
reaction (`Pause(d)`), so the voice is silent while his face is on screen.

It runs on the finished MP4, after the camera box, like `facecam.apply`:

    react.apply(video, recording, [
        Reaction("the warning is back", 997.2, 2.0, "Again?!", "impact"),
    ])

`after` is the end of a caption (matched against the SRT), `src` the second
in the recording where the reaction starts, `caption` a line of text over it
(or ""), `sound` an `sfx` cue at its first frame (or "" for none - the look
at the camera plays silent).
"""

from __future__ import annotations

import re
import subprocess
import tempfile
from dataclasses import dataclass
from pathlib import Path

from ..core import facecam, sfx


@dataclass
class Reaction:
    after: str                  # the caption it follows, as the caption ends
    src: float                  # second in the recording it starts
    dur: float = 2.0
    caption: str = ""
    sound: str = "impact"
    punch: float = 1.35         # zoom it punches in to (1.0 = none)
    centre: tuple = (0.48, 0.38)   # his face, as fractions of the source frame
    # How long before the next line it ends. Negative: a hair past the cut,
    # so the old screen never flashes back between it and the next one
    # (2026-12-07, his review: "a couple of frames of the screen, remove
    # them"; 0.12 before that).
    before: float = -0.05
    # A small window over the screen instead of the whole frame - this
    # fraction of the frame's width, the screen blurred round it (2026-12-07:
    # "the facecam in a smaller window, not full screen").
    window: float = 0.0


@dataclass
class Overlay:
    """A drawn scene laid over the finished video (2026-12-02, his review:
    "I forgot to record proper reactions ... use the photo I attach" - the
    meme is a GIF and his photo, not a take). `layers` are
    `beats.scene` layers, their times in seconds into the overlay.

    `anchor="end"`: it fills the written pause after the caption `after`
    ends, like a `Reaction`. `"start"`: it starts `offset` seconds after
    the caption that starts with `after` begins - a sticker over a line
    being said. `full`: on the brand's ground over the whole frame; else
    transparent, the video showing round it."""
    after: str
    layers: list
    dur: float = 2.0
    full: bool = True
    anchor: str = "end"
    offset: float = 0.0
    # `anchor="end"`: how long before the next line it ends - more than the
    # 0.12 default leaves a break after it (2026-12-02: "add 1 sec break");
    # negative runs it on over the next line (an explosion clearing). A
    # hair past the cut by default (2026-12-07: "part of the previous clip
    # shows again"; it was 0.12 before, which showed it).
    before: float = -0.05
    # Blur the video under it, the screen it sits on still there behind
    # (2026-12-02: "add the gif over the previous line ... just blur it").
    blur: float = 0.0
    # Stop the blur this long before the end - a transition out of the screen
    # must not blur the screen coming in.
    blur_tail: float = 0.0
    # Run until the caption starting with this phrase begins - the screen's
    # own cut (2026-12-03: "make it disappear with the footage"); `dur` is
    # then ignored.
    until: str | None = None


def _start_at(srt: Path, phrase: str) -> float:
    caps = facecam.read_srt(srt)
    want = _n(phrase)
    for i, (a, b, text) in enumerate(caps):
        joined = _n(" ".join(c[2] for c in caps[i:i + 6]))
        if joined.startswith(want):
            return a
    raise ValueError(f"react: no caption starts with {phrase!r}")


def _n(s: str) -> str:
    return re.sub(r"[^a-z0-9 ]+", "", s.lower()).strip()


def _at(srt: Path, phrase: str) -> float:
    caps = facecam.read_srt(srt)
    want = _n(phrase)
    for a, b, text in caps:
        if _n(text).endswith(want) or want.endswith(_n(text)) and len(_n(text)) > 6:
            return b
    raise ValueError(f"react: no caption ends with {phrase!r}")


def _caption_png(text: str, W: int, H: int, out: Path) -> Path:
    from PIL import Image, ImageDraw, ImageFont
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    size = int(H * (0.085 if W > H else 0.05))
    try:
        f = ImageFont.truetype("/System/Library/Fonts/SFNS.ttf", size)
        f.set_variation_by_name("Heavy")
    except Exception:
        f = ImageFont.truetype("/System/Library/Fonts/Supplemental/Arial Bold.ttf", size)
    w = d.textlength(text, font=f)
    pad_x, pad_y = size * 0.55, size * 0.32
    cx, cy = W / 2, H * (0.80 if W > H else 0.72)
    box = (cx - w / 2 - pad_x, cy - size / 2 - pad_y, cx + w / 2 + pad_x, cy + size / 2 + pad_y)
    # A white pill, the word in black - the keyword pill look.
    d.rounded_rectangle(box, radius=int(size * 0.45), fill=(255, 255, 255, 245))
    d.text((cx, cy), text, font=f, fill=(12, 12, 16, 255), anchor="mm")
    im.save(out)
    return out


def apply(video: Path, recording: Path, reactions: list[Reaction],
          srt: Path | None = None, out: Path | None = None) -> Path:
    """Cut each reaction in over `video` (in place unless `out`)."""
    video = Path(video)
    srt = srt or video.with_suffix(".srt")
    W, H, _ = facecam._probe(video)
    sw, sh, _ = facecam._probe(recording)
    work = Path(tempfile.mkdtemp(prefix="react-"))
    lead = facecam.stream_lead(recording)
    inputs, chain, cues = [], [], []
    last = "0:v"
    for k, r in enumerate(reactions):
        if isinstance(r, Overlay):
            from ..core.frame import LANDSCAPE, VERTICAL
            from ..core.brand import OKTAI
            from ..longform.beats.scene import render_clip
            t = (_at(srt, r.after) - r.dur - r.before if r.anchor == "end"
                 else _start_at(srt, r.after) + r.offset)
            if r.until:
                import dataclasses
                r = dataclasses.replace(r, dur=_start_at(srt, r.until) - t)
            clip = work / (f"o{k}.mp4" if r.full else f"o{k}.mov")
            frame = LANDSCAPE if W > H else VERTICAL
            got = render_clip(r.layers, r.dur, clip, OKTAI, frame, t0=t,
                              transparent=not r.full)
            inputs += ["-itsoffset", f"{t:.3f}", "-i", str(clip)]
            idx = len([x for x in inputs if x == "-i"])
            if r.blur:
                chain.append(f"[{last}]boxblur=luma_radius={int(r.blur)}:luma_power=2"
                             f":enable='between(t,{t:.3f},{t + r.dur - r.blur_tail:.3f})'[b{k}]")
                last = f"b{k}"
            chain.append(f"[{last}][{idx}:v]overlay=eof_action=pass:format=auto[o{k}]")
            last = f"o{k}"
            cues += [(t + c, kind) for c, kind in got]
            continue
        # A caption runs on through the written pause after its line, so its
        # end is the next line's start: the reaction fills the pause and
        # ends just before that line (2026-12-01, the first cut put both
        # over the next sentence).
        t = _at(srt, r.after) - r.dur - r.before
        # The source crop at the output's aspect, around his face; the punch
        # in is a crop that tightens over the first 0.15 s, then holds.
        # Cover the frame from the source around his face, then punch in:
        # a per-frame scale (crop cannot change its size over time) and a
        # centred crop back to the frame, tightening over 0.15 s, then held.
        aspect = W / H
        ch = sh if sw / sh >= aspect else int(sw / aspect)
        cw = int(ch * aspect)
        cx, cy = r.centre[0] * sw, r.centre[1] * sh
        x0 = int(max(0, min(sw - cw, cx - cw / 2)))
        y0 = int(max(0, min(sh - ch, cy - ch / 2)))
        fx = (cx - x0) / cw          # the face, as a fraction of the crop
        fy = (cy - y0) / ch
        z = f"(1+{r.punch - 1:.3f}*min(1,t/0.15))"
        vf = (f"crop={cw}:{ch}:{x0}:{y0},scale={W}:{H}:flags=lanczos,setsar=1,fps=30,"
              f"scale=w='trunc({W}*{z}/2)*2':h='trunc({H}*{z}/2)*2':eval=frame:flags=bicubic,"
              f"crop={W}:{H}:x='max(0,min(iw-{W},iw*{fx:.4f}-{W}/2))'"
              f":y='max(0,min(ih-{H},ih*{fy:.4f}-{H}/2))',"
              f"eq=contrast=1.06:saturation=1.08")
        clip = work / f"r{k}.mp4"
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", f"{r.src + lead:.3f}",
                        "-t", f"{r.dur:.3f}", "-i", str(recording), "-an", "-vf", vf,
                        "-c:v", "libx264", "-crf", "14", "-pix_fmt", "yuv420p", str(clip)],
                       check=True)
        inputs += ["-itsoffset", f"{t:.3f}", "-i", str(clip)]
        idx = len([x for x in inputs if x == "-i"])      # 0 is the video
        lbl = f"v{k}"
        if r.window:
            # Scaled down in a white rim, centred, over the screen blurred.
            ww = int(W * r.window) // 2 * 2
            wh = int(ww * H / W) // 2 * 2
            rim = max(4, int(W * 0.005)) // 2 * 2
            chain.append(f"[{last}]boxblur=luma_radius=14:luma_power=2"
                         f":enable='between(t,{t:.3f},{t + r.dur:.3f})'[{lbl}z]")
            chain.append(f"[{idx}:v]scale={ww}:{wh},pad={ww + 2 * rim}:{wh + 2 * rim}"
                         f":{rim}:{rim}:white[{lbl}w]")
            chain.append(f"[{lbl}z][{lbl}w]overlay=(W-w)/2:(H-h)/2-H*0.03"
                         f":eof_action=pass:format=auto[{lbl}a]")
        else:
            chain.append(f"[{last}][{idx}:v]overlay=eof_action=pass:format=auto[{lbl}a]")
        last = f"{lbl}a"
        if r.caption:
            png = _caption_png(r.caption, W, H, work / f"c{k}.png")
            inputs += ["-loop", "1", "-t", f"{r.dur:.3f}", "-itsoffset", f"{t + 0.12:.3f}",
                       "-i", str(png)]
            idx = len([x for x in inputs if x == "-i"])
            chain.append(f"[{last}][{idx}:v]overlay=eof_action=pass:format=auto"
                         f":enable='between(t,{t + 0.12:.3f},{t + r.dur:.3f})'[{lbl}b]")
            last = f"{lbl}b"
        if r.sound:
            cues.append((t, r.sound))
        # A short static flick out of it, back to the edit.
        cues.append((t + r.dur - 0.06, "tv_static_soft"))
    wav = work / "track.wav"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(video), "-vn",
                    "-c:a", "pcm_s16le", str(wav)], check=True)
    sfx.mix(wav, work / "track-react.wav", cues, gain=0.2, kit="oktai")
    n_in = len([x for x in inputs if x == "-i"])
    dst = out or video.with_name(video.stem + ".react" + video.suffix)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(video), *inputs,
                    "-i", str(work / "track-react.wav"),
                    "-filter_complex", ";".join(chain), "-map", f"[{last}]",
                    "-map", f"{n_in + 1}:a", "-c:a", "aac", "-b:a", "256k",
                    "-c:v", "libx264", "-crf", "17", "-preset", "medium",
                    "-pix_fmt", "yuv420p", "-movflags", "+faststart", str(dst)],
                   check=True)
    for f in work.iterdir():
        f.unlink()
    work.rmdir()
    if out is None:
        dst.replace(video)
        return video
    return dst
