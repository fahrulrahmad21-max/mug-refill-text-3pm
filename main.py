"""Write the empty mug's 3 PM refill text to /output/entry.txt."""

import os

OPENING = "3:01 PM. Still empty."
COMPLAINT = "You said 'one more email' an hour ago."
BARGAIN = "Refill me and I'll pretend that fourth coffee was a personality, not a problem."


def build_line() -> str:
    return f"{OPENING} {COMPLAINT} {BARGAIN}"


def main() -> None:
    line = build_line()
    assert 1 <= len(line) <= 159, len(line)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(line)


if __name__ == "__main__":
    main()
