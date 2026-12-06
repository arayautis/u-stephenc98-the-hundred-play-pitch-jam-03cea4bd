# Mabel's 47 Doors — entrypoint for make.fun's "The Hundred-Play Pitch Jam".
# The entry is one four-line game pitch (Name / Hook / Core loop / Why replay),
# plain text, <= 120 words / 800 characters. This script writes it to
# /output/entry.txt deterministically: the same bytes on every run, no network,
# no randomness, no clock. Python 3, standard library only.
#
# The pitch was drafted in DRAFTS.md (three variants, one chosen): Mabel, 71, a
# retired locksmith, has one night to open the 47 doors of her childhood home
# before the demolition crew arrives at dawn. Each run re-deals which brass key
# opens which door and hides a different keepsake behind a different door, so
# the player keeps coming back to rescue the one memory they missed.

import os

PITCH = (
    "Mabel's 47 Doors\n"
    "Mabel, 71, a retired locksmith, has one night to open the 47 doors of the "
    "house she grew up in before the demolition crew arrives at dawn.\n"
    "In the first 30 seconds you pull three brass keys from her apron pocket, "
    "try one in the nearest door, and either hear the click or the lock laugh "
    "at you.\n"
    "Every run re-deals which key opens which door and hides a different "
    "keepsake behind a different door: her wedding photo, her son's first "
    "shoe, the letter she never sent, so you keep coming back to rescue the "
    "one memory you missed.\n"
)

MAX_CHARS = 800
MAX_WORDS = 120


def main():
    text = PITCH
    if not (1 <= len(text) <= MAX_CHARS):
        raise SystemExit("entry.txt: %d chars, must be 1-%d" % (len(text), MAX_CHARS))
    words = text.split()
    if len(words) > MAX_WORDS:
        raise SystemExit("entry.txt: %d words, must be <= %d" % (len(words), MAX_WORDS))
    lines = [line for line in text.split("\n") if line]
    if len(lines) != 4:
        raise SystemExit("entry.txt: %d non-empty lines, must be exactly 4" % len(lines))
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text)
    print("wrote %s (%d chars, %d words, %d lines)"
          % (out_path, len(text), len(words), len(lines)))


if __name__ == "__main__":
    main()
