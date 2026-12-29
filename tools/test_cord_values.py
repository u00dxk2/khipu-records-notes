"""Tests for cord_values.py on made-up cords. Run: python test_cord_values.py"""
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
from cord_values import read_cord  # noqa: E402


def S(cl, place, n):
    return [{"cluster_id": cl, "type": "S", "value": 10 ** place}] * n


def cl(i, n):
    return {"cluster_id": i, "num_knots": n}


def check(name, got, want):
    if got != want:
        sys.exit(f"FAILED {name}: got {got}, want {want}")
    print("ok", name)


# 3,425 = 3 thousands, 4 hundreds, 2 tens, long knot of 5
check("3425", read_cord([cl(1, 3), cl(2, 4), cl(3, 2), cl(4, 1)],
                        S(1, 3, 3) + S(2, 2, 4) + S(3, 1, 2) + [{"cluster_id": 4, "type": "L", "value": 5}]), (3425, "ok"))
# 305: internal zero = no tens cluster at all
check("305", read_cord([cl(1, 3), cl(2, 1)], S(1, 2, 3) + [{"cluster_id": 2, "type": "L", "value": 5}]), (305, "ok"))
check("figure-eight-21", read_cord([cl(1, 2), cl(2, 1)], S(1, 1, 2) + [{"cluster_id": 2, "type": "E", "value": 1}]), (21, "ok"))
check("blank-cord-is-not-zero", read_cord([], []), (None, "blank"))
check("rows-equal-num-knots", read_cord([cl(1, 2)], S(1, 1, 2)), (20, "ok"))
check("rows-exceed-num-knots", read_cord([cl(1, 2)], S(1, 1, 4)), (None, "unknown:cluster-count-mismatch"))
check("bad-type", read_cord([cl(1, 1)], [{"cluster_id": 1, "type": "TF", "value": 10}]), (None, "unknown:knot-type-TF"))
check("single-knot-in-units", read_cord([cl(1, 1)], [{"cluster_id": 1, "type": "S", "value": 1}]), (None, "unknown:knot-value-inconsistent"))
check("two-clusters-same-place", read_cord([cl(1, 1), cl(2, 1)], S(1, 1, 1) + S(2, 1, 1)), (None, "unknown:duplicate-place"))
check("knot-outside-cluster", read_cord([cl(1, 1)], S(1, 1, 1) + S(9, 1, 1)), (None, "unknown:knot-outside-cluster"))
check("ten-singles-not-one-digit", read_cord([cl(1, 10)], S(1, 1, 10)), (None, "unknown:cluster-not-one-digit"))
check("long-knot-turns-disagree", read_cord([cl(1, 1)], [{"cluster_id": 1, "type": "L", "value": 5, "turns": 4}]), (None, "unknown:long-knot-turns-disagree"))
check("long-knot-turns-agree", read_cord([cl(1, 1)], [{"cluster_id": 1, "type": "L", "value": 5, "turns": 5.0}]), (5, "ok"))
check("long-knot-turns-null-ok", read_cord([cl(1, 1)], [{"cluster_id": 1, "type": "L", "value": 5, "turns": None}]), (5, "ok"))
check("fraction-of-a-knot", read_cord([cl(1, 5.5)], S(1, 1, 5)), (None, "unknown:cluster-count-mismatch"))
check("fraction-of-a-turn", read_cord([cl(1, 1)], [{"cluster_id": 1, "type": "L", "value": 5, "turns": 5.5}]), (None, "unknown:long-knot-turns-disagree"))
print("ALL PASS")
