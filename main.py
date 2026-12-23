"""Entry for the make.fun bounty: the elevator explains itself.

The line (118 of 160 characters, one line, no title, no quotes):
    I refuse to reach 9 because the man in the squeaky shoes is
    waiting there with another 40-minute story about his boat.

Why this one: first person, petty, and specific. The elevator is not
broken, it is avoiding a person -- floor 9, the squeaky shoes (you can
hear him coming, which is how the elevator knows), and the dreaded
"another" 40-minute boat story. Every detail is small and human, the
refusal is stated up front like a confession, and the laugh is saved
for the back half: the boat. Anyone who has been trapped in a lift
with a talker is on the elevator's side instantly.

Candidates considered:
1. The chosen line (118 chars): one clear grudge, punch at the end.
2. "I stopped between 4 and 5 because Gary from accounting pressed
   every button again and I need a minute to decide which floor he
   deserves least." (142 chars) Gary is vivid, but the ending is
   wordy and the joke diffuses.
3. "I'm parked between 6 and 7 until someone apologizes for the fish
   lunch, the wet umbrella, and pressing Close while I was still
   loading a stroller." (146 chars) Good list, but three grudges
   compete and none gets the final beat.

Deterministic, standard library only. Writes the entry text as UTF-8
with no trailing newline to $ENTRY_OUTPUT (default /output/entry.txt).
"""

import os

ENTRY = (
    "I refuse to reach 9 because the man in the squeaky shoes is "
    "waiting there with another 40-minute story about his boat."
)

assert len(ENTRY) <= 160, len(ENTRY)
assert "\n" not in ENTRY, "must be one line"


def main() -> None:
    output = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    with open(output, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
