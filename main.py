"""One Line: The Fridge at Midnight — entry for @berkahmuse.

Angle: reopening the fridge again and again as if its contents could
refresh, respawn, or reroll like game loot — the half onion never does.
"""

import os
import sys

# Tightened after the internal duel in DUEL.md: "a third time" shows the
# repeated opening instead of asserting it, and "inside" was dead weight.
LINE = (
    "At midnight I reopen the fridge a third time like a loot chest, "
    "hoping the half onion has rerolled into something legendary."
)


def validate(line: str) -> str:
    """Enforce the gate locally: one sentence, 1-280 chars, clean spacing."""
    if not isinstance(line, str):
        raise TypeError("entry must be text")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if not line.strip():
        raise ValueError("entry must not be only whitespace")
    if line != line.strip():
        raise ValueError("entry must not have leading or trailing padding")
    if "  " in line:
        raise ValueError("entry must not contain double spaces")
    if not 1 <= len(line) <= 280:
        raise ValueError(f"entry must be 1-280 characters, got {len(line)}")
    # One sentence: exactly one terminal punctuation mark, at the very end.
    if line[-1] not in ".!?":
        raise ValueError("entry must end with sentence punctuation")
    if any(mark in line[:-1] for mark in ".!?"):
        raise ValueError("entry must be a single sentence")
    line.encode("utf-8")  # gate requires UTF-8 text
    return line


def main() -> int:
    line = validate(LINE)
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(line + "\n")
    print(f"wrote {path}: {len(line)} characters")
    return 0


if __name__ == "__main__":
    sys.exit(main())
