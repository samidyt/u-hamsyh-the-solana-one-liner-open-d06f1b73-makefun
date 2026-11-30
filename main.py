"""The Solana One-Liner Open — make.fun bounty entry.

Writes a single line of copy pitching Solana to someone who has never
used the network, to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).

The line: one sentence, plain words, about the network itself — what it
does and what it enables. No coin, no price, no promised return.
"""

import os

# The entry: a single line, capped at 200 characters by the bounty rules.
ENTRY = (
    "Solana is the network where paying a friend, buying a coffee, or "
    "playing a game finishes before you put your phone down — "
    "for less than a cent."
)


def main() -> None:
    line = ENTRY.strip()
    if not line:
        raise SystemExit("entry line is empty")
    if len(line) > 200:
        raise SystemExit(f"entry line is {len(line)} characters, over the 200 cap")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(line)
    print(f"wrote {path} ({len(line)} characters)")


if __name__ == "__main__":
    main()
