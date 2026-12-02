"""Late Again: Funniest One-Line Excuse.

Writes a single original excuse for being late to work (again) to
``entry.txt`` inside ``$MAKEFUN_OUTPUT_DIR`` (default ``/output``).
Standard library only; the output is deterministic.
"""

import os
from pathlib import Path

EXCUSE = (
    "My front door recognised me from yesterday and refused to open "
    "until I apologised to it properly."
)


def write_entry(directory: str | None = None) -> Path:
    """Write the excuse to entry.txt and return its path."""
    if not 1 <= len(EXCUSE) <= 159:
        raise ValueError(f"excuse must be 1-159 characters, got {len(EXCUSE)}")
    target = Path(directory or os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    target.mkdir(parents=True, exist_ok=True)
    entry = target / "entry.txt"
    entry.write_text(EXCUSE, encoding="utf-8")
    return entry


def main() -> None:
    path = write_entry()
    print(f"Wrote {len(EXCUSE)} characters to {path}")


if __name__ == "__main__":
    main()
