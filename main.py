#!/usr/bin/env python3
"""Funniest Late Excuse: One Sentence.

Writes one sentence to /output/entry.txt: the funniest excuse for
arriving late to a meeting — a GPS detour through a farmers market,
a wedding, and a goose coup.
"""

import os

LINE = (
    "Sorry I am late \u2014 my GPS rerouted me through a farmers market, a "
    "wedding, and what I can only describe as a goose coup, and the geese won."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        # The file is the sentence and nothing else: no trailing newline.
        f.write(LINE)


if __name__ == "__main__":
    main()
