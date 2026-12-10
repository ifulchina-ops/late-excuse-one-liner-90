"""Funniest One-Line Excuse for Being Late — make.fun entry.

Writes a single excuse line to /output/entry.txt (UTF-8, 1-200 chars).
"""

from pathlib import Path

ENTRY = (
    "I lost a politeness standoff at the elevator — two strangers, "
    "one held door, and somehow we both ended up on the wrong floor."
)


def main() -> None:
    # Gate guard: one line, 1-200 characters, not only whitespace.
    assert "\n" not in ENTRY
    assert 1 <= len(ENTRY) <= 200 and ENTRY.strip()
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
