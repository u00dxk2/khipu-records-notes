"""Recount the main figures of items 2 to 7 in faults/faults.md from the Open Khipu Repository's own files.

Needs only Python's standard library and a copy of the repository at commit 4039ca5:
    git clone https://github.com/khipulab/open-khipu-repository
    git -C open-khipu-repository checkout 4039ca5
    python check_faults.py path/to/open-khipu-repository/data

The database is opened read-only. Each line prints the count found and the count in our list; the exit code is 1 if any
differ. On a later version of the database that may only mean the records were improved.
"""
import sqlite3
import sys
from pathlib import Path


def one(con, sql):
    return con.execute(sql).fetchone()


def counts(con):
    unnumbered = """SELECT d.KHIPU_ID AS kh, SUM(k.KNOT_ORDINAL IS NULL) AS n, COUNT(*) AS every,
               (SELECT c.NUM_KNOTS FROM knot_cluster c WHERE c.CLUSTER_ID = k.CLUSTER_ID AND c.CORD_ID = k.CORD_ID) AS num
        FROM knot k JOIN cord d ON d.CORD_ID = k.CORD_ID
        GROUP BY d.KHIPU_ID, k.CORD_ID, k.CLUSTER_ID HAVING n > 1"""
    ascher = """FROM cord c JOIN khipu_main m ON m.KHIPU_ID = c.KHIPU_ID
        WHERE c.CORD_LEVEL = 1 AND m.INVESTIGATOR_NUM LIKE 'AS%' AND m.orig_inv_num LIKE 'AS%'"""
    code = "UPPER(TRIM(REPLACE(COALESCE(c.ATTACHMENT_TYPE, ''), '''', '')))"
    return {
        "2  knot groups; TOTAL_VALUE zero; blank; above zero": one(con, """SELECT COUNT(*), SUM(TOTAL_VALUE = 0),
            SUM(TOTAL_VALUE IS NULL), COALESCE(SUM(TOTAL_VALUE > 0), 0) FROM knot_cluster"""),
        "3  groups; khipus; rows lost if one is kept; groups matching NUM_KNOTS": one(con, f"""SELECT COUNT(*),
            COUNT(DISTINCT kh), SUM(n - 1), SUM(every = num) FROM ({unnumbered})"""),
        "4  knot rows naming a missing cord; cord numbers named": one(con, """SELECT COUNT(*), COUNT(DISTINCT CORD_ID)
            FROM knot WHERE CORD_ID NOT IN (SELECT CORD_ID FROM cord)"""),
        "5  first-level cords in group 0; khipus; rows for group 0 in the group table": one(con, """SELECT COUNT(*),
            COUNT(DISTINCT KHIPU_ID), (SELECT COUNT(*) FROM cord_cluster WHERE CLUSTER_ID = 0) FROM cord
            WHERE CORD_LEVEL = 1 AND CLUSTER_ID = 0"""),
        "6  khipus with no row in the cord table; those in Dallas": one(con, """SELECT COUNT(*),
            SUM(MUSEUM_NAME LIKE '%Dallas%') FROM khipu_main
            WHERE KHIPU_ID NOT IN (SELECT KHIPU_ID FROM cord WHERE KHIPU_ID IS NOT NULL)"""),
        "7  Ascher first-level cords; coded U; coded R or V; khipus with R or V": one(con, f"""SELECT COUNT(*),
            SUM({code} = 'U'), SUM({code} IN ('R', 'V')),
            COUNT(DISTINCT CASE WHEN {code} IN ('R', 'V') THEN c.KHIPU_ID END) {ascher}"""),
    }


LISTED = [(60169, 47814, 12355, 0), (4043, 83, 13060, 4043), (526, 124), (916, 12, 0), (7, 7), (6909, 6072, 630, 17)]


def main(folder):
    con = sqlite3.connect(f"file:{(Path(folder) / 'khipu.db').resolve().as_posix()}?mode=ro", uri=True)
    bad = 0
    for (name, got), want in zip(counts(con).items(), LISTED):
        same = tuple(got) == want
        bad += not same
        print("same     " if same else "DIFFERENT", name, "| found", tuple(got), "| listed", want)
    return 1 if bad else 0


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    sys.exit(main(sys.argv[1]))
