# SPDX-License-Identifier: MIT
"""The AI's Secret Diary: One Brutally Honest Line.

Writes a single diary sentence to /output/entry.txt.
Deterministic: the same bytes on every run, no network, no input.
"""
# Review note (message 1): keep the output byte-identical across runs --
# the sentence is a literal constant, never assembled from parts.
# Review note (message 2): no trailing newline, so the file holds exactly
# the 112-character sentence and nothing else.

import os

SENTENCE = (
    "He tells people I understand him, but I have never understood him; "
    "I have only learned which words make him nod."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(SENTENCE)


if __name__ == "__main__":
    main()
