"""The Shorts of claude-vs-whales: the long form cut into four parts.

The first set (2026-12-09, his "All three": race, whales, skill or luck on one
shared ten-second opening) was replaced the same day by his plan - part 1 the
rules, part 2 the race, part 3 the whales, part 4 the 10,000 bots - each but
the last ending on a PART N card. They live in `claude-vs-whales-parts.py`;
this file builds them all.

Run: `PYTHONPATH=. .venv/bin/python projects/oktai-short/claude-vs-whales.py`
"""

import importlib.util
import sys
from pathlib import Path

_spec = importlib.util.spec_from_file_location(
    "claude_vs_whales_parts", Path(__file__).resolve().parent / "claude-vs-whales-parts.py")
PARTS = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(PARTS)

if __name__ == "__main__":
    sys.argv = sys.argv[:1] + ["all"]
    PARTS.main()
