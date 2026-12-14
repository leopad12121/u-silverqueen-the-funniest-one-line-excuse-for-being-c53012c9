"""The Funniest One-Line Excuse for Being Late — one text to /output/entry.txt. Deterministic."""

import os
from pathlib import Path

TEXT = "My train was delayed 47 minutes, so I walked the last 3 miles and got overtaken by that same train twice — my empty seat waved at me both times."


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(TEXT, encoding="utf-8")
    print(TEXT)


if __name__ == "__main__":
    main()
