"""Check matching/okr-to-kfg-2024.csv by comparing cord lengths, using nothing but the two public collections.

    pip install openpyxl
    python check_matching.py <okr folder>/data/khipu.db <kfg folder>/data/KFG_DB_Excel ../matching/okr-to-kfg-2024.csv

Sources: Open Khipu Repository at commit 4039ca5; Khipu Field Guide 2024 release, Zenodo 10.5281/zenodo.10472429.

Score: lengths are rounded to 0.1 cm and only positive ones kept. The score is twice the number of lengths the two records
share (counting repeats), divided by the number of lengths in both. A score of exactly 1 means the same rounded lengths, each as often. Scores are shown to two decimals, so 1.00 can also be a little less. A pair is
scored only if both records have at least 10 usable lengths. Names, museum numbers and cord values play no part.

It prints how the pairs score and compares each score with the one in the CSV. It also shows each listed workbook that fits
another record at 0.90 or more, if that is at least 0.20 above its own partner or its partner cannot be scored. In the
corrected list there should be none. --names tests each workbook against the KH number in its own file name instead, where
OKR has that number, and skips the comparison with the CSV: that shows the four misnumbered files. Only listed workbooks are read,
and a missing pair is not reported.
"""
import csv
import sqlite3
import sys
from collections import Counter, defaultdict
from pathlib import Path

MIN = 10


def length(v):
    try:
        x = round(float(str(v).strip()), 1)
    except (TypeError, ValueError):
        return None
    return x if 0 < x < float("inf") else None


def score(a, b):
    return 2 * sum((a & b).values()) / (sum(a.values()) + sum(b.values()))


def usable(c):
    return sum(c.values()) >= MIN


def okr_lengths(path):
    con = sqlite3.connect(f"file:{Path(path).resolve().as_posix()}?mode=ro", uri=True)
    out = defaultdict(Counter)
    for kh, v in con.execute("SELECT m.OKR_NUM, c.CORD_LENGTH FROM khipu_main m JOIN cord c ON c.KHIPU_ID = m.KHIPU_ID"):
        if (x := length(v)) is not None:
            out[kh][x] += 1
    return out


def workbook_lengths(path):
    import openpyxl
    wb = openpyxl.load_workbook(path, read_only=True, data_only=True)
    try:
        rows = wb["Cords"].iter_rows(values_only=True)
        at = [str(h) for h in next(rows)].index("Length")
        return Counter(x for r in rows if r and r[0] and (x := length(r[at])) is not None)
    finally:
        wb.close()


def main(db, folder, pairs, names):
    okr = okr_lengths(db)
    rows = list(csv.DictReader(open(pairs, encoding="utf-8")))
    print(f"pairs {len(rows)}; different records {len({r['okr_num'] for r in rows})}; "
          f"different workbooks {len({r['kfg_2024_workbook'] for r in rows})}")
    bands, better = Counter(), []
    wrong = 2 * len(rows) - len({r['okr_num'] for r in rows}) - len({r['kfg_2024_workbook'] for r in rows})  # repeats
    for r in rows:
        w = workbook_lengths(Path(folder) / f"{r['kfg_2024_workbook']}.xlsx")
        own = r["kfg_2024_workbook"] if names and r["kfg_2024_workbook"] in okr else r["okr_num"]
        s = score(w, okr[own]) if usable(w) and usable(okr[own]) else None
        bands["not scored" if s is None else "exactly 1" if s == 1 else "0.90 up to 1" if s >= .9 else
              "0.50 up to 0.90" if s >= .5 else "below 0.50"] += 1
        if not names and ("" if s is None else f"{s:.2f}") != r["length_score"]:
            wrong += 1
            print("  score differs from the CSV:", r["okr_num"], r["kfg_2024_workbook"], s, r["length_score"])
        if usable(w):
            best = max((k for k in okr if usable(okr[k])), key=lambda k: score(w, okr[k]))
            top = score(w, okr[best])
            if best != own and top >= .9 and (s is None or top - s >= .2):
                better.append(f"{r['kfg_2024_workbook']}.xlsx: {best} {top:.2f}, {own} {'not scored' if s is None else f'{s:.2f}'}")
    print("scores:", ", ".join(f"{k}: {v}" for k, v in sorted(bands.items())))
    print(f"workbooks that fit another record much better: {len(better)}")
    for x in better:
        print("  " + x)
    return 1 if wrong or (better and not names) else 0


if __name__ == "__main__":
    args = [a for a in sys.argv[1:] if a != "--names"]
    if len(args) != 3:
        sys.exit(__doc__)
    sys.exit(main(*args, "--names" in sys.argv))
