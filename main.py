"""Pitch the 1 kg High-Protein Pizza — make.fun entrypoint.

Reads entry.txt next to this file, validates the house gate
(UTF-8 text, 1-600 characters, a single line, not only whitespace)
and writes it byte-identical to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output). Python standard library only.
"""

import os
import sys

MAX_CHARS = 600


def main() -> int:
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.txt")

    with open(src, "rb") as f:
        raw = f.read()

    try:
        text = raw.decode("utf-8")
    except UnicodeDecodeError as exc:
        print(f"entry.txt is not valid UTF-8: {exc}", file=sys.stderr)
        return 1

    if not (1 <= len(text) <= MAX_CHARS):
        print(f"entry.txt is {len(text)} chars, must be 1-{MAX_CHARS}",
              file=sys.stderr)
        return 1
    if not text.strip():
        print("entry.txt is only whitespace", file=sys.stderr)
        return 1
    if text != text.strip():
        print("entry.txt must not have leading or trailing whitespace", file=sys.stderr)
        return 1
    if "\n" in text or "\r" in text:
        print("entry.txt must be a single line", file=sys.stderr)
        return 1

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "wb") as f:
        f.write(raw)

    print(f"wrote {len(text)} chars to {out_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
