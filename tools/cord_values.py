"""Read cord values from the knot rows of the Open Khipu Repository's khipu.db, and say so when a cord cannot be read.

Why not knot_cluster.TOTAL_VALUE: it is 0 or blank in every row at commit 4039ca5 (faults/faults.md, item 2).

Rule, for each cord:
  * no knot rows and no knot groups: 'blank'. This means no knots are recorded. It is NOT read as zero.
  * the number of knot rows in each group must equal the group's NUM_KNOTS.
  * a knot must be single (S, worth 10, 100, 1000 ...), long (L, worth 2 to 9) or figure-eight (E, worth 1).
  * a group is one digit: 1 to 9 single knots of one place value, or exactly one long or figure-eight knot.
  * a long knot whose recorded turns differ from its value is not read. Turns that are missing, zero or negative are ignored; a fraction of a turn is not read.
  * two groups at the same place are not read. A group recorded with no knots adds nothing (there are none at 4039ca5).
  * anything else is 'unknown:<reason>'. No value is filled in. Some real
    readings, such as single knots standing for units, fall outside these rules and come out as unknown.
The value is the sum of the groups. The rule follows the usual decimal reading (L. Leland Locke; Marcia and Robert Ascher).
A broken cord can still be read here: check cord.TERMINATION before you treat its value as complete.

    python cord_values.py path/to/khipu.db          how many first-level cords are read, blank or unknown
"""
from collections import defaultdict


def _pow10(n):
    if n < 1:
        return None
    k = 0
    while n % 10 == 0:
        n //= 10
        k += 1
    return k if n == 1 else None


def _whole(x):
    """x as a whole number, or None if it is not one."""
    try:
        f = float(x)
        return int(f) if f == int(f) else None
    except (TypeError, ValueError, OverflowError):
        return None


def read_cord(clusters, knots):
    """clusters: [{"cluster_id", "num_knots"}]; knots: [{"cluster_id", "type", "value", "turns" (may be left out)}]."""
    if not clusters and not knots:
        return None, "blank"
    ids = {c["cluster_id"] for c in clusters}
    by = defaultdict(list)
    for k in knots:
        if k["cluster_id"] not in ids:
            return None, "unknown:knot-outside-cluster"
        by[k["cluster_id"]].append(k)
    places = set()
    total = 0
    for c in clusters:
        ks = by.get(c["cluster_id"], [])
        if len(ks) != _whole(c["num_knots"]):
            return None, "unknown:cluster-count-mismatch"
        s = 0
        kinds = set()
        for k in ks:
            t = (k["type"] or "").strip().strip("'\"").upper()
            v = k["value"]
            if t not in ("S", "L", "E"):
                return None, "unknown:knot-type-" + (t or "blank")
            v = _whole(v)
            if v is None:
                return None, "unknown:knot-value-inconsistent"
            if t == "S" and not (v >= 10 and _pow10(v) is not None):
                return None, "unknown:knot-value-inconsistent"
            nt = k.get("turns")
            if t == "L" and nt is not None and _whole(nt) != v and not (_whole(nt) is not None and _whole(nt) <= 0):
                return None, "unknown:long-knot-turns-disagree"
            if t == "L" and not 2 <= v <= 9:
                return None, "unknown:knot-value-inconsistent"
            if t == "E" and v != 1:
                return None, "unknown:knot-value-inconsistent"
            s += v
            kinds.add((t, v) if t == "S" else ("units", None))
        if not ks:
            continue  # an empty group adds nothing
        # one digit: either 1..9 S knots all of one place value, or exactly one L/E knot (units)
        if len(kinds) != 1:
            return None, "unknown:cluster-not-one-digit"
        (kind, pv), = kinds
        if kind == "S":
            if not 1 <= len(ks) <= 9:
                return None, "unknown:cluster-not-one-digit"
            k10 = _pow10(pv)
        else:
            if len(ks) != 1:
                return None, "unknown:cluster-not-one-digit"
            k10 = 0
        if k10 in places:
            return None, "unknown:duplicate-place"
        places.add(k10)
        total += s
    return total, "ok"


def sequences_from_db(db, cord_level=1):
    """{khipu_id: [(cord_id, value or None, status), ...]} for cords of one level in (CORD_ORDINAL, CORD_ID) order."""
    clusters = defaultdict(list)
    for cord, cl, nk in db.execute("SELECT CORD_ID, CLUSTER_ID, NUM_KNOTS FROM knot_cluster"):
        clusters[cord].append({"cluster_id": cl, "num_knots": nk})
    knots = defaultdict(list)
    for cord, cl, t, v, nt in db.execute("SELECT CORD_ID, CLUSTER_ID, TYPE_CODE, knot_value_type, NUM_TURNS FROM knot"):
        knots[cord].append({"cluster_id": cl, "type": t, "value": v, "turns": nt})
    out = defaultdict(list)
    for kid, cord in db.execute("SELECT KHIPU_ID, CORD_ID FROM cord WHERE CORD_LEVEL=? ORDER BY KHIPU_ID, CORD_ORDINAL, CORD_ID", (cord_level,)):
        v, st = read_cord(clusters.get(cord, []), knots.get(cord, []))
        out[str(kid)].append((cord, v, st))
    return out


if __name__ == "__main__":
    import sqlite3
    import sys
    from collections import Counter
    from pathlib import Path
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    con = sqlite3.connect(f"file:{Path(sys.argv[1]).resolve().as_posix()}?mode=ro", uri=True)
    tally = Counter(status for cords in sequences_from_db(con).values() for _, _, status in cords)
    for status, n in tally.most_common():
        print(f"{n:6d}  {status}")
