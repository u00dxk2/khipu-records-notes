"""Pair the cords of two recordings of the same khipu, in order, and leave out cords with more than one good partner.

    from match_cords import Cord, match
    a = [Cord("white", 40.0), Cord("brown", 31.5, subsidiaries=1)]
    match(a, a)   ->   ([0, 1], "same")

The result gives, for each cord of the first recording, the position of its partner in the second, or None, and the
direction found: "same", "reversed", or None when the two directions fit about equally well (then nothing is paired).

How it works. Pairs must keep their order. Pairing two cords costs 1 if the colours differ, up to 1 for length (the
difference divided by 4 cm), and 0.7 if they carry different numbers of subsidiaries. An unknown colour costs 0.5, and so does
a length that is unknown or belongs to a damaged cord. Leaving a cord out costs 1.5. A cord keeps its partner only if every pairing within 1.0 of the
best total gives it that same partner; if one of them leaves it out, it is left out. If the two directions are within 1.0
of each other, no cord is paired. Knots and values are never used, so agreement between them can be studied after.

Limits. It assumes both recordings are of one khipu; it does not test that. The costs were chosen by us for one planned comparison that never ran on real khipus. The method was checked
against brute force on small made-up cases (test_match_cords.py). How well it pairs real recordings is not known.
Standard library only.
"""
from fractions import Fraction
from typing import NamedTuple, Optional

GAP, SLACK = Fraction(3, 2), Fraction(1)


class Cord(NamedTuple):
    colour: Optional[str]           # any label, or None if it cannot be told
    length: Optional[float]         # in cm, or None
    damaged: bool = False           # cut or broken, so its length is not compared
    subsidiaries: int = 0


def cost(a, b):
    colour = Fraction(1, 2) if a.colour is None or b.colour is None else Fraction(int(a.colour != b.colour))
    if a.length is None or b.length is None or a.damaged or b.damaged:
        length = Fraction(1, 2)
    else:
        length = min(abs(Fraction(str(a.length)) - Fraction(str(b.length))) / 4, Fraction(1))
    return colour + length + (0 if a.subsidiaries == b.subsidiaries else Fraction(7, 10))


def table(step, n, m):
    """t[i][j]: the best total for the first i and first j cords."""
    t = [[GAP * (i + j) for j in range(m + 1)] for i in range(n + 1)]
    for i in range(1, n + 1):
        for j in range(1, m + 1):
            t[i][j] = min(t[i - 1][j] + GAP, t[i][j - 1] + GAP, t[i - 1][j - 1] + step(i - 1, j - 1))
    return t


def align(first, second):
    """(best total, partner of each cord of the first recording, or None)."""
    n, m = len(first), len(second)
    c = [[cost(a, b) for b in second] for a in first]
    ahead = table(lambda i, j: c[i][j], n, m)
    behind = table(lambda i, j: c[n - 1 - i][m - 1 - j], n, m)
    best, partners = ahead[n][m], []
    for i in range(n):
        left_out = min(ahead[i][j] + GAP + behind[n - 1 - i][m - j] for j in range(m + 1))
        near = [j for j in range(m) if ahead[i][j] + c[i][j] + behind[n - 1 - i][m - 1 - j] <= best + SLACK]
        partners.append(near[0] if len(near) == 1 and left_out > best + SLACK else None)
    return best, partners


def match(first, second):
    same, forward = align(first, second)
    back, backward = align(first, second[::-1])
    if abs(same - back) <= SLACK:
        return [None] * len(first), None
    if same < back:
        return forward, "same"
    return [None if j is None else len(second) - 1 - j for j in backward], "reversed"
