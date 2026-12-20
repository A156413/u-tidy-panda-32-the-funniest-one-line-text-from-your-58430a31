import os

ENTRY = "Snooze five: blanket wins, cold floor loses, and your 9 a.m. standup gets 'camera off, in transit' from a man in yesterday's socks."
TITLE = 'Fifth Snooze, Final Notice'


def main():
    assert "\n" not in ENTRY and "\r" not in ENTRY
    assert 1 <= len(ENTRY) <= 139
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
