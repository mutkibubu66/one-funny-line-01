"""One Funny Line — make.fun entry (program/v1).

Writes a single original funny line to /output/entry.txt.

The line sets up an everyday purchase (a standing desk bought for
health) and lands the payoff in the last few words: the desk has
not cured the sitting at all, it has only promoted the chair.
Pure standard library, fully deterministic: the same line, byte
for byte, on every run. No network, no model call.
Revised: economy gate keeps the line at 15-25 words.
"""

import os

LINE = (
    "I bought a standing desk to sit less, and now it just holds "
    "my chair at a taller, more judgmental height."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    line = LINE
    # Gate checks: 1-200 characters, not only whitespace, single line,
    # one sentence ending with a period, no leading/trailing space.
    assert 1 <= len(line) <= 200, f"line is {len(line)} chars, must be 1-200"
    assert line.strip(), "line must not be only whitespace"
    assert "\n" not in line and "\r" not in line, "line must be a single line"
    assert line == line.strip(), "line must not have leading/trailing space"
    assert line.endswith("."), "line must end with a period"
    assert line.count(".") == 1, "line must be exactly one sentence"
    assert len(line.split()) <= 25, "line must stay economical: every word earns its place"
    assert len(line.split()) >= 15, "line must set something up: too short to land a payoff"

    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(line)

    # Round-trip check: what was written is exactly what we meant.
    with open(OUTPUT_PATH, "r", encoding="utf-8") as f:
        assert f.read() == line, "round-trip mismatch"

    print(f"Wrote {len(line)} chars to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
