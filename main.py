"""make.fun one-line entry: "One Bold Line: Crypto and AI Predictions for 2027".

Run it and it drops the entry line into entry.txt under
$MAKEFUN_OUTPUT_DIR (or /output when that is unset), with no
trailing newline at the end of the file.
"""

import os
from pathlib import Path

# The entry line: 171 characters in UTF-8; the brief allows 1-200.
# Kept in two parts so the line stays readable in the source.
LINE = (
    "By December 2027, an AI agent will hold a funded crypto wallet, pay a human contractor "
    "in stablecoins for a task, and file the tax paperwork before the human remembers to."
)


def main():
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
