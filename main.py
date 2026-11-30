#!/usr/bin/env python3
"""One-Line Language Roast — Perl.

Writes a single roast line (at most 160 characters) about one programming
language to /output/entry.txt.

Deterministic, standard library only, no network access. The roast is a
fixed string baked into this file, so every run produces byte-identical
output.

The joke: Perl's reputation as a "write-only" language. Its sigil-heavy,
punctuation-dense syntax means even the author struggles to read their own
code a day later — like a ransom note typed by a cat on the keyboard.

Why Perl: at build time the roast competition already had heavy coverage of
Go, JavaScript, TypeScript, Java, Rust, Python, Bash and COBOL, and no Perl
entry at all, so this jab is fresh as well as true.
"""

import os

ROAST = (
    "Perl: the only language where your own code from yesterday reads like "
    "a ransom note typed by a cat walking across the keyboard."
)

MAX_CHARS = 160
OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    line = ROAST.strip()
    if "\n" in line or "\r" in line:
        raise ValueError("roast must be a single line")
    if len(line) > MAX_CHARS:
        raise ValueError(f"roast is {len(line)} chars, over the {MAX_CHARS} limit")
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(line + "\n")


if __name__ == "__main__":
    main()
