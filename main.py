"""Explain Your Job to Grandma in One Line — make.fun entry.

Writes one sentence (<=25 words) explaining a modern job so a grandma
both understands it and laughs, to entry.txt in the output directory.
"""

import os
import re
import shutil
import sys
from pathlib import Path

LINE = (
    "Grandma, I run a biscuit company's social media, where strangers "
    "argue with biscuits online and demand an apology from the biscuits."
)


def output_dir() -> Path:
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")


def check(line: str) -> None:
    words = line.split()
    assert 1 <= len(line) <= 200, f"char count {len(line)} outside 1-200"
    assert len(words) <= 25, f"{len(words)} words exceeds 25"
    sentences = [s for s in re.split(r"[.!?]+", line) if s.strip()]
    assert len(sentences) == 1, f"expected 1 sentence, got {len(sentences)}"
    assert line == line.strip() and "\n" not in line


def main() -> int:
    check(LINE)
    out = output_dir()
    out.mkdir(parents=True, exist_ok=True)
    # Clear the output dir's CONTENTS only — never remove the dir itself
    # (the grader's /output is a mount point; removing it throws EBUSY).
    for child in out.iterdir():
        if child.is_dir() and not child.is_symlink():
            shutil.rmtree(child)
        else:
            child.unlink()
    target = out / "entry.txt"
    target.write_text(LINE + "\n", encoding="utf-8")
    # Read back and re-run the gate on exactly what landed on disk, so a
    # truncated or re-encoded write fails here instead of at the scorer.
    written = target.read_text(encoding="utf-8")
    assert written == LINE + "\n", "entry.txt readback mismatch"
    check(written.strip())
    return 0


if __name__ == "__main__":
    sys.exit(main())
