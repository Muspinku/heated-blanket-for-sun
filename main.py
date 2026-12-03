#!/usr/bin/env python3
"""heated-blanket-for-sun - make.fun entry for
u-azazex-sell-a-comb-to-a-bald-man-in-one-line-f43277da.

Python 3.13, standard library only. Writes a single sales line
selling something absurd to the person who needs it least to
/output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt when set).

The entry is a fixed string: the program is deterministic and writes
exactly this text, no trailing newline, so the gate sees 1-199
characters of UTF-8 and nothing else.
"""

import hashlib
import os
import sys

# The entry (revision 3):
# v1 "Comb, yours for just $2: your scalp has never looked better,
# and this one comes with a money-back guarantee." (108) - it names
# the thing and a price, but it retells the comb and the bald man:
# the brief weighs originality fourth and says the pair must be
# unexpected, not the comb and the bald man retold.
# v2 "Sunscreen SPF 50, only $7.99: even the sun gets sunburned
# working a double shift." (80) - a different pair, but no nudge a
# buyer could act on, and "double shift" is a familiar joke shape;
# the laugh lands mid-line instead of in the last few words.
# v3 (final, tightened in audit): "Heated blanket, yours for just $10:
# the sun has spent four billion years warming the whole planet, so
# tonight it deserves to feel warm for a change." - a real pitch: it
# names the thing, gives a price, gives a reason a buyer could act
# on, plays the absurdity dead straight, and the laugh lands in the
# last few words. The pair is unexpected: selling warmth to the thing
# that makes warmth. Audit swapped "warming everyone else" for
# "warming the whole planet": more concrete and visual, same
# punchline. 148 characters, one line.
ENTRY = ("Heated blanket, yours for just $10: the sun has spent "
         "four billion years warming the whole planet, so tonight "
         "it deserves to feel warm for a change.")

MAX_CHARS = 199


def fail(message):
    """Abort with a clear error: a bad entry must never be written."""
    print(f"error: {message}", file=sys.stderr)
    raise SystemExit(1)


def check_entry(text):
    """Guard the gate: one line, inside the cap, clean ASCII."""
    if len(text) < 1 or len(text) > MAX_CHARS:
        fail(f"entry is {len(text)} characters, cap is {MAX_CHARS}")
    if not text.strip():
        fail("entry is only whitespace")
    if "\n" in text or "\r" in text:
        fail("entry must be a single line")
    if text != text.strip():
        fail("entry has leading or trailing whitespace")
    if "  " in text:
        fail("entry contains a double space")
    for char in text:
        code = ord(char)
        if code < 0x20 or code > 0x7E:
            fail("entry contains a non-printable-ASCII character")
    if len(text.encode("utf-8")) > MAX_CHARS:
        fail("entry is over the cap in bytes")
    if text.count(".") != 1 or not text.endswith("."):
        fail("entry must be exactly one sentence")
    # The brief is a sales pitch for an absurd mismatch: the line
    # must name the thing, give a price, and sell it to the person
    # who needs it least - and the pair must be unexpected, not the
    # comb and the bald man retold.
    if "heated blanket" not in text.lower():
        fail("entry does not name the thing being sold")
    if "$10" not in text:
        fail("entry does not give a price")
    if "comb" in text.lower() and "bald" in text.lower():
        fail("entry retells the comb and the bald man")


def main():
    check_entry(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out_dir, exist_ok=True)
        target = os.path.join(out_dir, "entry.txt")
        with open(target, "w", encoding="utf-8", newline="") as handle:
            handle.write(ENTRY)
    except OSError as exc:
        fail(f"cannot write entry.txt under {out_dir}: {exc}")
    # Verify the write round-trips byte for byte: what the grader reads
    # must be exactly the entry above, with nothing appended or lost.
    try:
        with open(target, "rb") as handle:
            written = handle.read()
    except OSError as exc:
        fail(f"entry.txt could not be read back under {out_dir}: {exc}")
    if written != ENTRY.encode("utf-8"):
        fail("entry.txt does not match ENTRY after writing")
    digest = hashlib.sha256(written).hexdigest()
    print(f"wrote entry.txt: {len(ENTRY)} chars, "
          f"{len(written)} bytes, sha256 {digest}")


if __name__ == "__main__":
    main()
