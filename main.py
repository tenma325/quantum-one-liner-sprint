"""Quantum One-Liner Sprint - a computer that is sure and unsure at once.

Written for the make.fun bounty 'Quantum One-Liner Sprint'
(u-adzinsyariif): exactly one line, at most 280 characters, in the
voice of a quantum computer, or a joke about superposition,
entanglement or Schroedinger's cat.

The angle chosen here is the honest quantum confession: the machine
really did try the calculation in every branch at once, and that
abundance of answers is exactly why it cannot give one plain answer.

Being 0 percent sure and 100 percent confident at the same time is
not a contradiction for this speaker; it is its job description,
and the deadpan percentages are what make the line land in one go.

Revision note: the percentages were swapped in an earlier draft so
the uncertainty came second; putting confidence last gives the
machine the final, smuggest word, which reads funnier aloud.
"""

from pathlib import Path

ENTRY = (
    "I ran your calculation in every universe at once, and somehow "
    "I'm still 0% sure and 100% confident in all of them."
)


def quantum_voice_holds(line: str) -> bool:
    """The line must stay one quantum joke inside the limit.

    It needs the many-universes setup, the simultaneous certainty
    and uncertainty, and no second line hiding behind a newline.
    """
    return (
        len(line) <= 280
        and "\n" not in line
        and "every universe" in line
        and "0% sure" in line
        and "100% confident" in line
    )


def main() -> None:
    assert quantum_voice_holds(ENTRY), "the quantum voice must hold"
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
