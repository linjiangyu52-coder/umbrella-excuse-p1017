#!/usr/bin/env python3
"""Your Umbrella Broke in the Rain: One Sentence, Its Funniest Excuse.

The umbrella's defence is built in three beats: the plea (in my
defense), the evidence (bought at a gas station in a drought, for
loose change), and the verdict (this gust is the first time either
of us has seen its job description). The assembled sentence is
checked against the contest gate and written to /output/entry.txt.
"""

import os

PLEA = "In my defense"
EVIDENCE = "you bought me at a gas station in a drought for loose change"
VERDICT = (
    "this sideways gust is the first time either of us "
    "has seen my job description"
)

LINE = f"{PLEA}, {EVIDENCE}, so {VERDICT}."


def check(line):
    """Gate checks: one sentence, 1-200 characters, concrete detail."""
    assert 1 <= len(line) <= 200, len(line)
    assert "\n" not in line, "must be a single line"
    assert line.endswith("."), "must end as one sentence"
    assert line.count(".") == 1, "exactly one sentence, no full stops inside"
    for detail in ("gas station", "drought", "loose change", "gust"):
        assert detail in line, f"missing concrete detail: {detail}"
    return line


def main():
    line = check(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    if not os.path.isdir(out_dir):
        out_dir = "output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(line)
    print(f"wrote {len(line)} characters ({len(line.split())} words) to {path}")
    print(line)


if __name__ == "__main__":
    main()
