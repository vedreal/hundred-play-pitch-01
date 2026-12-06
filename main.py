#!/usr/bin/env python3
"""The Hundred-Play Pitch Jam entry.

Writes one four-line game pitch to /output/entry.txt:
Name, Hook (one sentence), Core loop (first 30 seconds), Why replay.
The text is fixed and deterministic: the same bytes on every run.
"""

import os

ENTRY = (
    "Name: The Last Elevator\n"
    "Hook: The hotel's last elevator only goes up, every floor is a "
    "ten-second disaster, and you are the bellhop who must deliver one "
    "suitcase to the roof.\n"
    "Core loop: The doors open on a flooded ballroom, you grab the "
    "suitcase, dodge a runaway luggage cart, and jam the doors shut "
    "before the water follows you in.\n"
    "Why replay: The hotel shuffles its 100 floors every run, floods, "
    "fires, weddings, a goat, and each climb hands the suitcase to a new "
    "guest with a new reward, so the staircase is never the same twice.\n"
)


def main() -> None:
    # Self-check against the competition gate before writing anything:
    # UTF-8 text, 1 to 800 characters, not only white space, exactly the
    # four lines the pitch needs (Name, Hook, Core loop, Why replay).
    text = ENTRY
    assert 1 <= len(text) <= 800, f"entry is {len(text)} chars, gate is 1-800"
    assert text.strip(), "entry must not be only white space"
    lines = [line for line in text.splitlines() if line.strip()]
    assert len(lines) == 4, f"entry has {len(lines)} lines, expected 4"
    for prefix in ("Name: ", "Hook: ", "Core loop: ", "Why replay: "):
        assert any(line.startswith(prefix) for line in lines), (
            f"entry is missing its {prefix.strip()} line"
        )

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
