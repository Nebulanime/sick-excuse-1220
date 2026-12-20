"""One-line excuse for calling in sick — make.fun bounty entry.

Writes the exact single-line entry (no trailing newline) to
/output/entry.txt after validating length and line count.
"""

import os

# The entry: one line, at most 160 characters.
ENTRY = "I'm calling in sick because my immune system saw my calendar, laughed, and resigned effective immediately."
MAX_LENGTH = 160
OUTPUT_PATH = "/output/entry.txt"


def validate(entry: str) -> None:
    """Enforce the bounty format: non-empty, <=160 chars, exactly one line."""
    if not entry:
        raise ValueError("entry must be non-empty")
    if len(entry) > MAX_LENGTH:
        raise ValueError(f"entry must be at most {MAX_LENGTH} characters")
    if len(entry.splitlines()) != 1:
        raise ValueError("entry must be exactly one line")


def main() -> None:
    validate(ENTRY)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
