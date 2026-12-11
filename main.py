"""Emit the one-line excuse for the make.fun competition.

The whole entry is a single sentence: the confession that follows
"it works on my machine" when production disagrees. Keeping it as one
constant means the text the judge reads is exactly the text below,
with no templating surprises in between.
"""

import os
from pathlib import Path

# The excuse itself. Specifics do the work: the leftover env var, where
# it came from, and the hour production noticed.
EXCUSE = (
    "It works on my machine because my .env still has SKIP_AUTH=1 "
    "from the hackathon; at 3:12 a.m. production rudely started "
    "checking passwords."
)


def output_path() -> Path:
    """Where the harness expects the entry text.

    MAKEFUN_OUTPUT_DIR wins when set (local runs and grading alike);
    otherwise fall back to the sandbox's conventional /output.
    """
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR")
    base = Path(configured) if configured else Path("/output")
    return base / "entry.txt"


def main() -> None:
    # Gate guard: the competition allows at most 200 characters and
    # exactly one line. Fail loudly here rather than ship an entry the
    # scorer would reject unread.
    assert "\n" not in EXCUSE, "excuse must stay on one line"
    assert 1 <= len(EXCUSE) <= 200, f"excuse is {len(EXCUSE)} chars, cap is 200"

    target = output_path()
    target.parent.mkdir(parents=True, exist_ok=True)
    # One line, one trailing newline, UTF-8 — nothing else in the file.
    target.write_text(EXCUSE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
