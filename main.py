"""Write the one-line contest entry to /output/entry.txt.

The bounty requires a single line of text under 140 characters, so the
entry is validated before anything is written: no line breaks or tabs,
no leading/trailing whitespace, and a hard 139-character ceiling.
"""

import os

# Escalating stakes in one breath: snooze count -> physical defeat ->
# the excuse typed to the standup -> the visual punchline (yesterday's socks).
ENTRY = "Snooze five: blanket wins, cold floor concedes, and your 9 a.m. standup gets 'camera off, in transit' from a man in yesterday's socks."
TITLE = 'Fifth Snooze, Final Notice'
MAX_CHARS = 139  # bounty limit is strictly under 140 characters
OUTPUT_PATH = "/output/entry.txt"


def validate(entry: str) -> None:
    """Reject anything that would break the one-line format."""
    if not entry or entry != entry.strip():
        raise ValueError("entry must be non-empty with no surrounding whitespace")
    if any(ch in entry for ch in "\n\r\t"):
        raise ValueError("entry must be a single line with no tabs")
    if len(entry) > MAX_CHARS:
        raise ValueError(f"entry is {len(entry)} chars, limit is {MAX_CHARS}")


def main() -> None:
    validate(ENTRY)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    # Write exactly the entry text, no trailing newline, so the file
    # itself is the single line the judges read.
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(OUTPUT_PATH, 0o644)
    print(f"{TITLE}: wrote {len(ENTRY)} chars to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
