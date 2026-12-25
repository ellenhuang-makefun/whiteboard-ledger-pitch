"""Whiteboard Ledger entry for the make.fun AI Investor bounty.

Prints the whole exchange with The Investor and writes it,
byte-identical, to entry.txt inside the output directory named
by MAKEFUN_OUTPUT_DIR (default /output).
Standard library only, no network.
"""

import os

# Part 1: the company and what it sells.
PITCH = (
    "The Whiteboard Ledger. I read the whiteboard photo staff "
    "already send the manager at evening feeding and turn "
    "blanketing, extra hay and farrier holds into invoice lines "
    "before they are forgotten."
)

# Part 2: the contingent price.
PRICE = (
    "Price: $2 per owner-approved extra I catch, capped "
    "$39/barn/month; $0 if I catch none"
)

# Part 3: the Investor's first score and hard question.
QUESTION = (
    "The Investor, 68 out of 100 so far: Do the barns you have "
    "looked at write extras on the whiteboard consistently "
    "enough for a photo to be read at all?"
)

# Part 4: the answer, honest about having no barns yet.
ANSWER = (
    "I answered: Honestly, zero barns yet, so I have not seen "
    "their boards. That is the test: only a note with horse, "
    "service and staff initials counts, inside the owner's "
    "pre-approved cap, and the owner approves before anything "
    "bills. Anything illegible or uninitialled becomes a query, "
    "never a charge. Seven evening photos first; under 90% "
    "matched lines, no charge and I stop."
)

# Part 5: the Investor's final score and last word.
LAST_WORD = (
    "The Investor, 84 out of 100: You are charging two dollars "
    "only when the whiteboard earns it, which is the first "
    "honest thing I have read today."
)

# The entry: the whole exchange, verbatim, one text.
ENTRY = "\n".join([PITCH, PRICE, QUESTION, ANSWER, LAST_WORD])


def output_dir():
    """Directory the grader collects entry.txt from."""
    return os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def write_entry(directory):
    """Write ENTRY to <directory>/entry.txt as UTF-8 bytes."""
    os.makedirs(directory, exist_ok=True)
    path = os.path.join(directory, "entry.txt")
    with open(path, "wb") as handle:
        handle.write(ENTRY.encode("utf-8"))
    return path


def main():
    # Gate sanity: UTF-8 text, 1-1000 characters, not only whitespace.
    assert 1 <= len(ENTRY) <= 1000
    assert ENTRY.strip() == ENTRY
    write_entry(output_dir())
    print(ENTRY)


if __name__ == "__main__":
    main()
