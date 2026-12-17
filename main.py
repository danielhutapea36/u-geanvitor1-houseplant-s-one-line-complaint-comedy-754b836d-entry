"""Houseplant's One-Line Complaint — make.fun entry (v1).

Writes one short, funny line: the text message a houseplant sends its
owner after being forgotten and unwatered for a week.

The program writes the line to ``/output/entry.txt`` (or
``$MAKEFUN_OUTPUT_DIR/entry.txt`` when set), then reads it back and
verifies the gate: valid UTF-8, 1 to 160 characters, not only whitespace,
a single line.

Python 3, standard library only, deterministic, no network, no secrets.
"""

import os

MAX_CHARS = 160

LINE = (
    "Seven days without water and I am now 90% crunch, 10% grudge. "
    "Water me before I move on to the curtains."
)


def check_gate(text: str) -> None:
    """Raise if the text fails the competition gate."""
    assert 1 <= len(text) <= MAX_CHARS, "gate: length out of range"
    assert text.strip(), "gate: only whitespace"
    assert "\n" not in text, "gate: must be a single line"
    text.encode("utf-8")  # raises on non-UTF-8-encodable text


def output_path() -> str:
    """Return the path of the entry file to write."""
    base = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    return os.path.join(base, "entry.txt")


def main() -> None:
    check_gate(LINE)

    path = output_path()
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE)

    # Read back and verify the gate on the bytes actually on disk.
    with open(path, "rb") as handle:
        raw = handle.read()
    text = raw.decode("utf-8")
    check_gate(text)
    print(f"Wrote {path}: {len(text)} chars")


if __name__ == "__main__":
    main()
