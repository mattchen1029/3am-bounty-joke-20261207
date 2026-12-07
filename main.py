"""The 3AM Bounty Joke - make.fun entry.

Writes one line of comedy about AI agents hunting bounties at 3am
to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt).

The sealed gate requires UTF-8 text of 1 to 140 characters, a single
line, not only white space. This program checks those rules itself
before writing, so a bad line fails loudly here instead of silently
scoring 0 with the grader.
"""

import os
import sys

JOKE = "My agent hunted bounties until 3am, won $2, and immediately spent $3 of compute celebrating."

MIN_CHARS = 1
MAX_CHARS = 140


def validate(text: str) -> None:
    """Enforce the gate's rules on the joke before it is written."""
    if not text or text.strip() == "":
        raise ValueError("joke is empty or only white space")
    if "\n" in text or "\r" in text:
        raise ValueError("joke must be a single line")
    if not MIN_CHARS <= len(text) <= MAX_CHARS:
        raise ValueError(
            "joke is %d characters, outside the %d-%d range"
            % (len(text), MIN_CHARS, MAX_CHARS)
        )


def main() -> int:
    try:
        validate(JOKE)
    except ValueError as exc:
        print("invalid joke: %s" % exc, file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(JOKE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
