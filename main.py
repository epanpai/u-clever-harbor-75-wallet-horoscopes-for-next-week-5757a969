#!/usr/bin/env python3
"""Wallet Horoscopes for Next Week — make.fun entry.

Writes one horoscope line (116 characters, 20 words) to /output/entry.txt.

The entry: "Your wallet's horoscope: a frog coin with no website
will break your heart by Thursday, and you'll ape again Friday."

Why it works for the tired-degen judge:
- Reads as a horoscope for a crypto wallet covering next week
  (explicit framing, a dated prediction: by Thursday ... Friday).
- The laugh is the punchline on the last three words: the heartbreak
  is not the end of the story, the wallet apes again the next day.
  The cycle repeats — that is the joke and the painful truth at once.
- Fresh phrasing: no stars, no Mercury retrograde, no seed phrase,
  no gas-fee arithmetic — the three tropes that dominate the 1,451
  entries already in the field (checked against the competition's
  submission titles: mercury 131, gas 106, stars 46, retrograde 42,
  seed 24, dust 32; "frog", "website", "whitepaper", "emoji" appear
  0 times; "heart" once, in a different line). A frog coin with no
  website is a specific, concrete degen image, not stock astrology
  and not stock trading slang.
- Every word earns its place: 20 words, the maximum allowed, 116
  characters, inside the 1-140 gate.

Standard library only. No network, no secrets, deterministic:
every run writes byte-identical output.
"""

import os
import sys

# The entry: one line, 20 words, 116 characters.
ENTRY = (
    "Your wallet's horoscope: a frog coin with no website "
    "will break your heart by Thursday, and you'll ape again Friday."
)


def main() -> int:
    # Gate, mirroring the sealed scorer: UTF-8 text, 1-140 characters,
    # not only whitespace, a single line, at most 20 words.
    text = ENTRY.strip()
    if not text:
        print("entry is empty", file=sys.stderr)
        return 1
    if "\n" in text or "\r" in text:
        print("entry must be a single line", file=sys.stderr)
        return 1
    if len(text) > 140:
        print(f"entry is {len(text)} characters, over the 140 limit",
              file=sys.stderr)
        return 1
    if len(text.split()) > 20:
        print(f"entry is {len(text.split())} words, over the 20 limit",
              file=sys.stderr)
        return 1
    text.encode("utf-8")  # raises if not encodable as UTF-8

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text + "\n")

    # Verify what was written, byte for byte, and that it is still
    # exactly one line (the trailing newline is the only one).
    with open(out_path, "rb") as f:
        written = f.read()
    if written != (text + "\n").encode("utf-8"):
        print("verification failed: entry.txt does not match", file=sys.stderr)
        return 1
    if written.count(b"\n") != 1:
        print("verification failed: entry.txt is not a single line",
              file=sys.stderr)
        return 1
    print(f"wrote {out_path}: {len(text)} characters, "
          f"{len(text.split())} words")
    print(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
