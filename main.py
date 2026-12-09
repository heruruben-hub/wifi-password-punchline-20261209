# SPDX-License-Identifier: MIT
"""Wi-Fi Password Punchline Sprint entry."""

import os

ENTRY = (
    "Dad hid the Wi-Fi password under the router; now every guest visit "
    "starts with furniture yoga and ends with the serial number."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 140
    assert "\n" not in ENTRY
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
    except OSError:
        os.makedirs("output", exist_ok=True)
        path = os.path.join("output", "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
