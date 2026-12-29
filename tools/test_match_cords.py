"""Check match_cords.py against brute force: every possible ordered pairing of small made-up khipus is tried.
Both sides use the same cost function, so this checks the search and the leaving-out rule, not the costs.

    python test_match_cords.py [cases]        default 500
    python test_match_cords.py --broken       the same with a wrong rule put in on purpose; this should fail
"""
import random
import sys
from collections import Counter
from fractions import Fraction
from itertools import combinations
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import match_cords as mc  # noqa: E402

GAP, SLACK = Fraction(3, 2), Fraction(1)


def every_pairing(a, b):
    """The rule stated in match_cords.py, applied by listing all pairings."""
    totals = []
    for k in range(min(len(a), len(b)) + 1):
        for left in combinations(range(len(a)), k):
            for right in combinations(range(len(b)), k):
                pairs = dict(zip(left, right))
                totals.append((sum((mc.cost(a[i], b[j]) for i, j in pairs.items()), Fraction(0))
                               + GAP * (len(a) + len(b) - 2 * k), pairs))
    best = min(t for t, _ in totals)
    near = [p for t, p in totals if t <= best + SLACK]
    partners = []
    for i in range(len(a)):
        seen = {p.get(i) for p in near}
        partners.append(seen.pop() if len(seen) == 1 else None)
    return best, partners


def by_brute_force(a, b):
    (same, forward), (back, backward) = every_pairing(a, b), every_pairing(a, b[::-1])
    if abs(same - back) <= SLACK:
        return [None] * len(a), None
    if same < back:
        return forward, "same"
    return [None if j is None else len(b) - 1 - j for j in backward], "reversed"


def cords(r, n):
    return [mc.Cord(None if r.random() < .1 else r.choice(["white", "brown", "blue"]),
                    None if r.random() < .08 else 20 + r.randrange(12) / 2, r.random() < .1, r.randrange(2)) for _ in range(n)]


def second_look(r, a):
    """The same khipu recorded again: some cords lost, some colours and lengths read differently."""
    out = [c._replace(colour=r.choice(["white", "brown", "blue"]) if r.random() < .15 else c.colour,
                      length=c.length if c.length is None else c.length + r.randrange(-3, 4) / 2) for c in a if r.random() > .15]
    return out or a[:1]


def main(cases, broken):
    if broken:
        mc.SLACK = Fraction(5, 4)
    r, seen, wrong = random.Random(20261228), Counter(), 0
    for _ in range(cases):
        a = cords(r, r.randint(1, 5))
        b = second_look(r, a) if r.random() < .8 else cords(r, r.randint(1, 5))
        if r.random() < .5:
            b = b[::-1]
        want = by_brute_force(a, b)
        wrong += mc.match(a, b) != want
        seen[f"direction {want[1]}"] += 1
        seen["cords paired"] += sum(j is not None for j in want[0])
        seen["cords left out"] += sum(j is None for j in want[0])
    print(f"{cases} made-up pairs of khipus, {wrong} differ from brute force | " + ", ".join(f"{k}: {v}" for k, v in sorted(seen.items())))
    return 1 if wrong else 0


if __name__ == "__main__":
    n = [a for a in sys.argv[1:] if a != "--broken"]
    sys.exit(main(int(n[0]) if n else 500, "--broken" in sys.argv))
