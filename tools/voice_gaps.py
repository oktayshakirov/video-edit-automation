"""Every silence the viewer hears between and inside his lines, measured.

    PYTHONPATH=. .venv/bin/python tools/voice_gaps.py <edl.json> <video.srt> [--min 0.30]

**Why (2026-12-03, clean-storage, his fourth review).** "Reduce the gap" came
back on lines whose written gap was already 0.15 s: the rest of the silence
was inside the takes - the quiet before a first word and after a last one -
where the script's numbers do not reach. This reads the voice's edit list
(`recording.<hash>.edl.json`, next to the take), finds where he is really
speaking in the source, and prints each silence in the *finished* video's
seconds: how long it is heard, the words on both sides, and the source
seconds to pin or drop. `*` marks one inside a written pause.
"""

from __future__ import annotations

import json
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from video_automation.core.facecam import read_srt  # noqa: E402
from video_automation.core.recorded import SR, _floor_db, load_audio  # noqa: E402

OVER = 22.0         # dB over the room: a voice, not a breath


def silences(edl: Path, floor_s: float = 0.30) -> list[dict]:
    d = json.loads(Path(edl).read_text())
    audio = load_audio(Path(d["audio"]))
    hop = SR // 100
    n = len(audio) // hop
    db = 10 * np.log10((audio[:n * hop].reshape(n, hop) ** 2).mean(axis=1) + 1e-12)
    db -= _floor_db(audio)
    runs = []                           # (out start, out end, src start, src end)
    for s in d["segments"]:
        if s.get("gap"):
            continue
        rate = s.get("rate", 1.0)
        a, b = int(s["src"] * 100), int((s["src"] + s["dur"] * rate) * 100)
        for i in range(a, min(b, n)):
            if db[i] > OVER:
                o = s["out"] + (i / 100 - s["src"]) / rate
                if runs and o - runs[-1][1] < 0.06:
                    runs[-1][1], runs[-1][3] = o + 0.01, i / 100 + 0.01
                else:
                    runs.append([o, o + 0.01, i / 100, i / 100 + 0.01])
    runs = [r for r in runs if r[1] - r[0] >= 0.04]        # not a click
    gaps = [s for s in d["segments"] if s.get("gap")]
    out = []
    for p, q in zip(runs, runs[1:]):
        if q[0] - p[1] >= floor_s:
            w = sum(max(0.0, min(q[0], g["out"] + g["dur"]) - max(p[1], g["out"])) for g in gaps)
            out.append({"t0": p[1], "t1": q[0], "dur": q[0] - p[1], "written": w,
                        "src_end": p[3], "src_next": q[2]})
    return out


def main(argv: list[str]) -> int:
    floor_s = 0.30
    if "--min" in argv:
        k = argv.index("--min")
        floor_s = float(argv[k + 1])
        del argv[k:k + 2]
    if len(argv) != 2:
        print(__doc__)
        return 1
    caps = read_srt(Path(argv[1]))
    for g in silences(Path(argv[0]), floor_s):
        mid = (g["t0"] + g["t1"]) / 2
        before = next((c[2] for c in reversed(caps) if c[0] <= g["t0"]), "")
        after = next((c[2] for c in caps if c[0] >= mid - 0.25), "")
        print(f"{int(g['t0'] // 60)}:{g['t0'] % 60:05.2f}  {g['dur']:.2f}s heard, "
              f"{g['written']:.2f} written{'*' if g['written'] >= 0.9 else ' '} "
              f"src {g['src_end']:.2f} -> {g['src_next']:.2f}  | {before[-32:]} | {after[:32]}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
