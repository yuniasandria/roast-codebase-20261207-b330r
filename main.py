"""One Line, No Mercy: Roast Your Codebase — v1.

Writes the winning roast line to $MAKEFUN_OUTPUT_DIR/entry.txt.
Pure stdlib (os, pathlib only). Deterministic, no network, no subprocess.
"""

import os
from pathlib import Path

LINE = (
    "There are 63 copies of the same helper pasted across the repo, "
    "and the bug lives in 62 of them."
)


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", ""))
    if not out_dir:
        raise SystemExit("MAKEFUN_OUTPUT_DIR is not set")
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
