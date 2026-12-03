"""His voice, cut and timed as the video will have it - without the picture.

    PYTHONPATH=. .venv/bin/python tools/voice_only.py <project name> [--min 0.5]

A minute instead of a render (2026-12-03): the speed, every silence that will
be heard (`tools/voice_gaps.py`) and the SRT. Writes to
`~/Movies/OktAI/<name>/voice/`; run it after a change to gaps, pins, drops or
patches, then render once.
"""

from __future__ import annotations

import importlib.util
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(ROOT), str(ROOT / "tools")]

import voice_gaps  # noqa: E402

from video_automation.core.recorded import build_narration_recorded  # noqa: E402
from video_automation.longform.meta import write_srt  # noqa: E402
from video_automation.longform.plan import flatten  # noqa: E402
from video_automation.oktai.build import folder, recording  # noqa: E402


def main(argv: list[str]) -> int:
    floor = argv[argv.index("--min") + 1] if "--min" in argv else "0.5"
    name = argv[0]
    spec = importlib.util.spec_from_file_location("p", ROOT / f"projects/oktai-long/{name}.py")
    p = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(p)
    sents, _, gaps = flatten(p.SECTIONS)
    rec = recording(name, "long", getattr(p, "WINDOW", None), getattr(p, "PINS", None),
                    getattr(p, "DROPS", None), patches=getattr(p, "PATCHES", None))
    out = folder(name) / "voice"
    build_narration_recorded(sents, out, rec, gap=gaps)
    srt = out / "voice.srt"
    write_srt(rec.captions, srt)
    print(f"{rec.applied_speed:.3f}x, {rec.captions[-1].end:.1f}s -> {out}")
    return voice_gaps.main([str(rec.edl), str(srt), "--min", floor])


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]) if len(sys.argv) > 1 else print(__doc__))
