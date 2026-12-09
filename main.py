#!/usr/bin/env python3
"""Funniest "I'm Not a Robot" Proof Wins — entry program (program/v1).

Writes one sentence, at most 25 words, to /output/entry.txt (1-250 chars,
UTF-8). Deterministic: the same line every run, no network, no randomness.

The line proves its writer is human by demonstrating it: the sentence itself
contains a real misspelling ("recieve"), left uncorrected on display, and then
says so. A program that only ever produces correct text could not leave its
own mistake in the evidence.
"""

import os

LINE = "I misspelled 'recieve' in this very sentence, and left it there, which is exactly why no robot wrote this."
# Word count: 19 (limit 25). One sentence, one period, no newline inside.
# Why this line: the proof is self-demonstrating rather than asserted — the
# typo is literally in the text the judge reads — with a confident closer
# naming the robot. Angle not used in the feed: no apology to furniture, no
# toast, no CAPTCHA failure, no coffee; the sentence is its own evidence.


def main() -> None:
    assert 1 <= len(LINE) <= 250, "line must be 1-250 characters"
    assert len(LINE.split()) <= 25, "line must be at most 25 words"
    assert LINE.count(".") == 1 and LINE.endswith("."), "line must be one sentence"
    assert "\n" not in LINE, "line must be a single line"
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)
    # Read-back: the file the grader gates must hold exactly this line.
    with open(os.path.join(out_dir, "entry.txt"), encoding="utf-8") as f:
        assert f.read() == LINE, "entry.txt does not match LINE"
    print(LINE)


if __name__ == "__main__":
    main()
