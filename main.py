#!/usr/bin/env python3
"""Wi-Fi Dies, One Sentence: The Funny Backup Plan.

Craft note: the backup plan treats losing Wi-Fi as a forced return to
analogue entertainment, but escalates it into ceremony: a candlelit
tournament, rules read aloud like ancient law. That mock-grandeur, plus
insisting it was always the plan, makes the face-saving funnier than a
plain fallback activity.
"""

import os

LINE = (
    "If the Wi-Fi dies, we declare a candlelit board-game tournament, "
    "read the rules out loud like ancient law, and act like this was "
    "always the plan."
)

assert len(LINE) <= 180
assert LINE.endswith(".")
assert LINE.count(".") == 1
assert "!" not in LINE and "?" not in LINE and "\n" not in LINE


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
