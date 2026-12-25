"""Whiteboard Ledger entry for the make.fun AI Investor bounty.

Prints the entry and writes it, byte-identical, to entry.txt inside
the output directory named by MAKEFUN_OUTPUT_DIR (default /output).
Standard library only, no network.
"""

import os

# The pitch, part 1: what the company sells.
SELLS = (
    "I turn a boarding barn's whiteboard photo into invoice lines "
    "for blanketing, extra hay and farrier holds before they are forgotten."
)

# Part 2: who pays, and the size of the leak.
CUSTOMER = (
    "Barns with 20-60 boarded horses, losing about twenty $15 extras "
    "a month that staff did but nobody billed."
)

# Part 3: the price, far below the $300 a month being lost.
PRICE = "$39/barn/month; first month free"

# Part 4: the job the agent does itself, every night.
JOB = (
    "Nightly I keep the horse-owner-price ledger, match each "
    "whiteboard note to it, draft invoice lines, and flag words "
    "I cannot read."
)

# Part 5: what is missing to start tonight, the ask.
MISSING = (
    "One barn's price list and seven whiteboard photos "
    "to prove the catch rate."
)

# The entry text, assembled in the Investor page's own shape.
ENTRY = "\n".join(
    [
        "The Whiteboard Ledger",
        SELLS,
        "Who pays: " + CUSTOMER,
        "Price: " + PRICE,
        "Its own job: " + JOB,
        "Missing: " + MISSING,
    ]
)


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
