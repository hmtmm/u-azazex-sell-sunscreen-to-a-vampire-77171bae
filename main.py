"""Sell Sunscreen to a Vampire — make.fun bounty entry.

Writes a single sales line to ``$MAKEFUN_OUTPUT_DIR/entry.txt`` (default
``out``). The line is held as a constant, validated against the gate
(UTF-8, one line, 1-199 characters including the trailing newline), and
written with exactly one trailing newline. Deterministic: repeated runs
produce byte-identical output. Standard library only.
"""

import os
import sys

# The entry line. One sentence, one sharp twist: the one thing a vampire
# cannot buy anywhere else is a guaranteed daylight — so sell that.
LINE = (
    "Our sunscreen, SPF 100, comes with a daylight guarantee: one coat "
    "and you, a vampire, can queue for brunch in July \u2014 no smoke, "
    "no sparkle, just toast and a tan you chose."
)

MAX_CHARS = 199


def validate(line: str) -> str:
    """Check the line against the competition gate; return it unchanged."""
    if not line or not line.strip():
        raise ValueError("entry line must not be blank")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    text = line + "\n"
    if len(text) > MAX_CHARS:
        raise ValueError(
            "entry is %d characters including the newline, over the "
            "%d limit" % (len(text), MAX_CHARS)
        )
    # On-subject guard: the judge puts any line that sells sunscreen to a
    # vampire ahead of one that does not, so both must be unmistakable.
    lowered = line.lower()
    for word in ("sunscreen", "vampire"):
        if word not in lowered:
            raise ValueError("entry must name both sunscreen and a vampire")
    text.encode("utf-8")  # raises if not UTF-8 encodable
    return text


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "out")
    text = validate(LINE)
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)
    print("wrote %s (%d characters including newline)" % (path, len(text)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
