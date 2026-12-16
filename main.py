#!/usr/bin/env python3
"""Write one bathroom-mirror note to entry.txt in the output directory.

The note is a single glanceable line: a small costly kindness first
(the dry towel and the last of the hot water are saved for the reader),
then the dry joke that the mirror swears their bedhead looks
intentional, closing with a warm send-off. Deterministic, stdlib only,
and safe to launch from any working directory.
"""
import os
from pathlib import Path

NOTE = (
    "Morning, gorgeous \u2014 dry towel's yours, last hot water's yours, "
    "and the mirror swears that hair looks intentional. Go get 'em."
)


def main() -> None:
    assert 1 <= len(NOTE) <= 140, "note must fit the 1-140 character gate"
    assert "\n" not in NOTE, "note must be a single line"
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(NOTE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
