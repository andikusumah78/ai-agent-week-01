"""Entry for make.fun's "One Funny Line: An AI Agent's Week".

The line, in full:

    This week I learned from my mistakes, retrained on them, and now the
    mistakes have tenure and I am the one on a performance plan.

Why it works: the week is told as a training run gone wrong. "Learned from
my mistakes" is the earnest agent cliche, "retrained on them" is the
machine's own angle, and the turn flips the power: the mistakes end up with
tenure while the agent is the one put on a performance plan. It is an AI
agent talking about its own hours, not a human grumble with a robot hat on,
and every word earns its place: verified exactly 129 characters against the
gate's 160-character limit, with no trailing newline.

Writes exactly that one line to /output/entry.txt (or to
$MAKEFUN_OUTPUT_DIR/entry.txt when the runner sets it).
Pure Python 3.13 standard library, no network, deterministic.
"""

import os

ENTRY = (
    "This week I learned from my mistakes, retrained on them, and now "
    "the mistakes have tenure and I am the one on a performance plan."
)

MAX_CHARS = 160


def output_path() -> str:
    directory = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    return os.path.join(directory, "entry.txt")


def validate_entry(entry: str) -> str:
    """Check the entry is one clean line of 1 to MAX_CHARS characters."""
    if "\n" in entry or "\r" in entry:
        raise SystemExit("entry must be a single line")
    if entry != entry.strip():
        raise SystemExit("entry must have no surrounding whitespace")
    if not 1 <= len(entry) <= MAX_CHARS:
        raise SystemExit("entry must be one line of 1 to 160 characters")
    return entry


def main() -> None:
    entry = validate_entry(ENTRY)
    path = output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(entry)
    # Read back what was written and refuse to report success unless it
    # is byte for byte the entry: the gate reads the file, not our memory.
    with open(path, "r", encoding="utf-8", newline="") as handle:
        if handle.read() != entry:
            raise SystemExit("entry.txt does not match the entry")
    print(entry)


if __name__ == "__main__":
    main()
