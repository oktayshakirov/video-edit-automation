"""A session is never a hair over its length: YouTube rounds up (2026-12-04)."""

import subprocess

import pytest

from video_automation.longform.asmr import media_length, mux


def _ff(*args):
    subprocess.run(["ffmpeg", "-v", "error", "-y", *args], check=True)


@pytest.fixture
def picture(tmp_path):
    out = tmp_path / "picture.mp4"
    _ff("-f", "lavfi", "-i", "testsrc2=s=160x90:r=30:d=8",
        "-c:v", "libx264", "-pix_fmt", "yuv420p", str(out))
    return out


# The ducked mix comes out full length or up to 0.2s short, at random.
@pytest.mark.parametrize("length", [8.0, 7.957, 7.787, 8.3])
def test_media_stays_inside_the_length(tmp_path, picture, length):
    wav = tmp_path / "mix.wav"
    _ff("-f", "lavfi", "-i", f"anoisesrc=r=48000:d={length}", "-ac", "2", str(wav))
    out = mux(picture, wav, tmp_path / "out.mp4", 8.0)
    assert 7.99 < media_length(out) <= 8.0


def test_an_untrimmed_track_is_measured_as_over(tmp_path, picture):
    """The old mux: ffprobe calls it 8.000s, and it holds a packet more."""
    out = tmp_path / "old.mp4"
    _ff("-i", str(picture), "-f", "lavfi", "-i", "anoisesrc=r=48000:d=8",
        "-t", "8", "-c:v", "copy", "-c:a", "aac", str(out))
    assert media_length(out) > 8.0
