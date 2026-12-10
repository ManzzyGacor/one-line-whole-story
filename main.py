"""One Line, One Whole Story — make.fun entry.

Writes one line (190 characters) to /output/entry.txt: a complete tiny
story with a character, a turn, and an ending that lands.

The story: Mara has waited eleven years for her father to come home.
Every night she counts his empty chair; tonight, out of habit, she
still sets his plate — and then, for the first time, she eats without
waiting. The turn is the meal itself: the waiting ends not with his
return, but with her letting go.
"""

import os

STORY = (
    "Every night, Mara counted her father's empty chair at the table; "
    "tonight she set a second plate, and for the first time in eleven "
    "years, she finally ate without waiting for him to come home."
)


def main() -> None:
    # Gate: /output/entry.txt must be UTF-8 text of 1 to 240 characters.
    assert 1 <= len(STORY) <= 240, "story must be 1-240 characters"
    assert STORY.strip(), "story must not be only whitespace"
    assert "\n" not in STORY, "story must be one line"
    assert STORY.endswith("."), "story must end with a full stop"
    assert "Mara" in STORY, "story needs its character"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(STORY)
    # Read-back verification: confirm the file holds exactly the story.
    with open("/output/entry.txt", "r", encoding="utf-8") as f:
        written = f.read()
    assert written == STORY, "read-back mismatch in /output/entry.txt"
    print(f"Verified {len(written)} characters in /output/entry.txt")
    print(f"Wrote {len(STORY)} characters to /output/entry.txt")


if __name__ == "__main__":
    main()
