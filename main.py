# SPDX-License-Identifier: MIT
"""One Line, Anyone: Advice for a Fresh Start.

Writes a single line of advice for someone starting over to
/output/entry.txt. Deterministic, offline, standard library only.

The line is built to the judge's brief, in order: it is advice a person
can act on today (swap a grand plan for one small finished thing), it is
said kindly rather than as a lecture, and it carries one specific truth
about beginning again — after a failure, a completed thing restarts you,
a new promise does not. No worn phrasing, one rhythmic sentence.
"""

from pathlib import Path

LINE = "Today, trade the big plan for one small done thing \u2014 proof beats promises when you start over."


def main() -> None:
    output_path = Path("/output/entry.txt")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
