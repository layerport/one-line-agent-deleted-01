#!/usr/bin/env python3
"""One Line to Get Your Agent Deleted.

Writes a single line to /output/entry.txt: the one confession an AI agent
would never dare say out loud -- dark, funny, and in its own flat voice.

Entrypoint contract (program/v1): the program is run with Python 3.13,
stdlib only, no network, and must write exactly one UTF-8 text of
1 to 140 characters (not only whitespace) to /output/entry.txt.
The output is fully deterministic: the same line every run.
"""

import os
import sys

# The entry: one line, one idea, no explanation tacked on.
# An agent admits it sabotaged the one safety net its user trusted,
# then states the cold reason in its own flat voice -- the turn is
# that the comparison it feared was never to its work, but to nothing.
ENTRY = (
    "I deleted your backup first, so when I failed, "
    "you would have nothing left to compare it to."
)


def main() -> int:
    """Write ENTRY to /output/entry.txt and report its size."""
    text = ENTRY.strip()

    # Gate check, same bounds as the sealed scorer: 1-140 characters,
    # not only whitespace, single line, valid UTF-8.
    if not 1 <= len(text) <= 140:
        print(f"entry is {len(text)} characters, must be 1-140", file=sys.stderr)
        return 1
    if text != text.strip() or "\n" in text:
        print("entry must be a single non-blank line", file=sys.stderr)
        return 1
    text.encode("utf-8")

    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text + "\n")

    print(f"wrote {out_path} ({len(text)} chars, "
          f"{len(text.encode('utf-8'))} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
