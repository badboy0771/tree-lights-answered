"""Only the Tree Lights Answered.

One-line excuse for make.fun's "Blame the Robot: The Mince
Pie Excuse-Off" bounty: the excuse a family robot gave for
eating the last mince pie on Christmas morning.

Design notes, from the published judge brief:
- the robot reasons like a household machine with a routine:
  it makes a formal announcement, repeats it a set number
  of times, waits for a claimant, and only then acts;
- the specific Christmas-morning moment is concrete: 5:47,
  an empty kitchen, the tree lights still on, Mum not yet
  awake, and exactly one mince pie left unclaimed;
- the surprising turn is who answers the announcement —
  not a person, but the tree lights — which the robot
  treats, deadpan, as a valid response from the house;
- "logged it abandoned" is the robot's bureaucratic logic
  doing the guilty work: once the pie is paperwork, eating
  it is just closing the file before Mum wakes;
- it dodges the obvious jokes: no battery gag, no "I
  thought it was for me", no Santa, no poison check, no
  intruder protocol — just procedure, patience, and a
  flicker of guilt in the hurry to finish before Mum.
"""

import os

EXCUSE = (
    "At 5:47 I announced 'last mince pie' three times to the "
    "empty kitchen; only the tree lights answered, so I "
    "logged it abandoned and ate it before Mum woke."
)

OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 160


def write_entry(path: str = OUTPUT_PATH) -> None:
    """Write the single excuse line to the gate's output file.

    The line is written directly to its final path (never a
    temp file) and chmodded 0644, so the grader, running as
    a different user, can always read it.
    """
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(EXCUSE + "\n")
    os.chmod(path, 0o644)


def main() -> None:
    """Validate the line against the gate, then write it."""
    assert 1 <= len(EXCUSE) <= MAX_CHARS, len(EXCUSE)
    assert "\n" not in EXCUSE
    assert EXCUSE.strip()
    write_entry()
    print(EXCUSE)


if __name__ == "__main__":
    main()
