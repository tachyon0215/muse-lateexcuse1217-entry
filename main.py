"""Write the one-line excuse for being late to work.

Picked from eight candidates scored against the judge brief
(see SELECTION.md): five alarms that unionized.
"""

import os

# Revision pass: the first draft ended flatly with the alarms taking
# "the morning off together". "Unionized and negotiated a later shift"
# keeps the workplace mirror, lands in one breath, and stays tight.
LINE = (
    "Sorry I'm late: I set five alarms, and they unionized "
    "and negotiated a later shift."
)

# Gate: one line of 1-140 characters, not only white space.
assert 1 <= len(LINE) <= 140
assert "\n" not in LINE and LINE.strip()


def main() -> None:
    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
    except OSError:
        out_dir = "."
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
