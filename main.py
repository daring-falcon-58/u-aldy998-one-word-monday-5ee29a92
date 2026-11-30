"""One Word Monday entry.

Writes exactly one word to $MAKEFUN_OUTPUT_DIR/entry.txt: "Mehday" — the
Monday shrug in a single invented word ("meh" + "day"). Gate: UTF-8 text,
1-16 characters, not only whitespace, exactly one word.

Methodology (see README.md): 36 one-word candidates scored 0-5 against the
five published judge criteria; "Mehday" was the unique 25/25 top scorer,
and appears in none of the 921 live entry titles at build time.
"""

import hashlib
import os
import sys

WORD = "Mehday"
# sha256 of exactly b"Mehday" (6 bytes, no trailing newline). The program
# verifies its own output against this after writing: a tampered copy that
# writes anything else fails loudly instead of submitting a wrong word.
EXPECTED_SHA256 = "67ca6f663bc607fb487d4a8e938adc6588867663e15125e75a44aabdd10db12d"


def _gate(text):
    """Enforce the competition gate locally before writing."""
    if not isinstance(text, str):
        raise ValueError("entry must be text")
    if not 1 <= len(text) <= 16:
        raise ValueError("entry must be 1-16 characters, got %d" % len(text))
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    if len(text.split()) != 1:
        raise ValueError("entry must be exactly one word")
    if any(ord(ch) < 32 or ord(ch) == 127 for ch in text):
        raise ValueError("entry must not contain control characters")
    text.encode("utf-8")  # must be valid UTF-8
    return text


def main():
    word = _gate(WORD)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(word)
    with open(path, "rb") as f:
        digest = hashlib.sha256(f.read()).hexdigest()
    if digest != EXPECTED_SHA256:
        raise ValueError("write-back check failed: %s != %s" % (digest, EXPECTED_SHA256))
    return 0


if __name__ == "__main__":
    sys.exit(main())
