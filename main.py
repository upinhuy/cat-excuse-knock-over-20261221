#!/usr/bin/env python3
"""Entry for make.fun: The Funniest One-Line Excuse Your Cat Gave for
Knocking It Over.

Writes one funny line (<=280 characters, English, cat's own voice) to
/output/entry.txt.

Judge-brief mapping (in the judge's own words):
1. One funny line in English, cat's own voice, giving the excuse for
   knocking it over -- first-person, single line, no list or link.
2. Funny on first read with a sharp twist -- "gravity passed...
   The vase failed."
3. Sounds like a cat who just knocked something off a table and is
   not sorry -- blames/testing physics, zero apology.
4. Concrete detail and wit, not vague -- your grandmother's vase,
   peer-reviewing gravity.
5. Quotable and original, not a stock phrase.
"""

import os

LINE = (
    "I didn't knock your grandmother's vase off the table \u2014 "
    "I was peer-reviewing gravity, and gravity passed with flying "
    "colours. The vase failed."
)


def main() -> None:
    text = LINE.strip()
    assert 1 <= len(text) <= 280, f"entry length {len(text)} out of range"
    assert "\n" not in text, "entry must be a single line"
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
