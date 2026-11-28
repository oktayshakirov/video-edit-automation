"""Grade the camera for the OktAI camera box: mirror it and apply his look.

    PYTHONPATH=. .venv/bin/python tools/oktai_grade.py NAME [--from FILE] [--no-flip]

Writes `long-cam.mp4` and `short-cam.mp4` (one file, the second an APFS clone)
into `~/Movies/OktAI/NAME/` from `recording.*` (or `--from`), which is where
`oktai.build` looks for the camera: the voice still comes from the original
recording, the face from the graded copy, synced by its own sound
(`facecam.sync_offset`).

**Why (2026-11-27, his review of ai-audiobooks):** "I flipped it so I'm facing
the actual video and not the opposite direction and I added 2 LUTs to make it
look more cinematic ... we can create a step where this is done, or maybe the
skill can do it ... I just want a good looking facecam video, the original
is plain." His Final Cut grade (Flipped, two Custom LUTs from his library at
79% and 56% mix, Color Wheels) was measured from 14 frame pairs of the raw and
graded takes and saved as one 33-point 3D LUT,
`assets/brand/oktai/facecam-look.cube` (mean error ~3/255). Applying it here
gives the same look on every new recording without opening Final Cut. A new
grade from him replaces the file: re-fit it from a raw/graded pair the same
way (the fit is in this tool's `fit`).
"""

from __future__ import annotations

import argparse
import os
import subprocess
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
LOOK = REPO / "assets/brand/oktai/facecam-look.cube"
RECORDINGS = Path(os.environ.get("OKTAI_RECORDINGS", Path.home() / "Movies/OktAI"))


def grade(src: Path, out: Path, flip: bool = True) -> Path:
    vf = ("hflip," if flip else "") + f"lut3d=file='{LOOK}':interp=tetrahedral"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(src), "-vf", vf,
                    "-c:v", "libx264", "-preset", "medium", "-crf", "18",
                    "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "160k", str(out)],
                   check=True)
    return out


def fit(raw: Path, graded: Path, out: Path = LOOK, n: int = 33,
        times=(30, 90, 150, 240, 330, 420, 510, 600, 690, 780, 870, 960)) -> Path:
    """Measure a grade: frame pairs of the raw take (mirrored) and his graded
    copy, binned into an `n`-point LUT where frames have the colour, a smooth
    cubic model of the whole mapping elsewhere."""
    import tempfile
    import numpy as np
    from PIL import Image
    from scipy.ndimage import gaussian_filter
    A, B = [], []
    with tempfile.TemporaryDirectory() as td:
        for t in times:
            a, b = Path(td) / f"a{t}.png", Path(td) / f"b{t}.png"
            for src, dst, vf in ((raw, a, "hflip,scale=640:360"), (graded, b, "scale=640:360")):
                subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(t), "-i", str(src),
                                "-frames:v", "1", "-vf", vf, str(dst)], check=True)
            A.append(np.asarray(Image.open(a).convert("RGB"), np.float32).reshape(-1, 3) / 255)
            B.append(np.asarray(Image.open(b).convert("RGB"), np.float32).reshape(-1, 3) / 255)
    A, B = np.concatenate(A), np.concatenate(B)

    def feats(x):
        r, g, b = x[:, 0], x[:, 1], x[:, 2]
        return np.stack([np.ones_like(r), r, g, b, r * r, g * g, b * b, r * g, r * b,
                         g * b, r ** 3, g ** 3, b ** 3, r * g * b], 1)
    coef, *_ = np.linalg.lstsq(feats(A), B, rcond=None)
    grid = np.linspace(0, 1, n)
    idx = np.clip(np.round(A * (n - 1)).astype(int), 0, n - 1)
    flat = idx[:, 0] + idx[:, 1] * n + idx[:, 2] * n * n
    cnt = np.bincount(flat, minlength=n ** 3)
    mean = np.stack([np.bincount(flat, weights=B[:, c], minlength=n ** 3)
                     for c in range(3)], 1) / np.maximum(cnt, 1)[:, None]
    r_i, g_i, b_i = np.meshgrid(np.arange(n), np.arange(n), np.arange(n), indexing="ij")
    k = (r_i + g_i * n + b_i * n * n).ravel()
    lat = np.zeros((n ** 3, 3))
    lat[k, 0], lat[k, 1], lat[k, 2] = grid[r_i.ravel()], grid[g_i.ravel()], grid[b_i.ravel()]
    w = np.clip(cnt / 40.0, 0, 1)[:, None]
    lut = np.clip(feats(lat) @ coef, 0, 1) * (1 - w) + mean * w
    L = lut.reshape(n, n, n, 3)
    L = np.stack([gaussian_filter(L[..., c], 0.8) for c in range(3)], -1)
    with open(out, "w") as fh:
        fh.write('TITLE "OktAI facecam look"\n')
        fh.write(f"LUT_3D_SIZE {n}\n")
        for v in np.clip(L.reshape(-1, 3), 0, 1):
            fh.write(f"{v[0]:.6f} {v[1]:.6f} {v[2]:.6f}\n")
    return out


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("name")
    ap.add_argument("--from", dest="src")
    ap.add_argument("--no-flip", action="store_true")
    a = ap.parse_args()
    folder = RECORDINGS / a.name
    src = Path(a.src) if a.src else next(
        (p for p in sorted(folder.glob("recording.*")) if p.suffix.lower() in (".mov", ".mp4")),
        None)
    if src is None:
        raise SystemExit(f"no recording.* in {folder}")
    out = grade(src, folder / "long-cam.mp4", flip=not a.no_flip)
    short = folder / "short-cam.mp4"
    short.unlink(missing_ok=True)
    subprocess.run(["cp", "-c", str(out), str(short)], check=True)
    print(out, short)


if __name__ == "__main__":
    main()
