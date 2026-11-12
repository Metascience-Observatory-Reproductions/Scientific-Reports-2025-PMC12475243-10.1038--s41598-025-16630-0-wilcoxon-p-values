"""Consistency checks on the printed Wilcoxon rank-sum tables of PMC12475243 that need no
random-number generator. Reads table12.csv, table13.csv, table16.csv and table17.csv
(transcribed from the article XML).

Run:  python checks.py
"""

import csv
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent
TABLES = {"Table 12": "table12.csv", "Table 13": "table13.csv",
          "Table 16": "table16.csv", "Table 17": "table17.csv"}


def parse(text):
    s = text.replace("−", "-").replace(" ", "")
    m = re.fullmatch(r"(\d+\.\d+)E([+-]?\d+)", s)
    return (float(f"{m.group(1)}E{m.group(2)}"), int(m.group(2))) if m else None


cells = []   # (table, function, comparison, text, value or None, exponent, H)
for t, fn in TABLES.items():
    rows = list(csv.reader(open(HERE / fn, encoding="utf-8")))
    head = rows[0]
    for r in rows[1:]:
        for c in range(1, len(head), 2):
            comp = head[c].rsplit(" P value", 1)[0]
            p = parse(r[c])
            cells.append((t, r[0], comp, r[c], p[0] if p else None, p[1] if p else None, r[c + 1]))

print("1. Counts per table (numeric p-values, NA cells, p < 0.05).")
for t in TABLES:
    num = [c for c in cells if c[0] == t and c[4] is not None]
    na = [c for c in cells if c[0] == t and c[4] is None]
    print(f"   {t}: {len(num)} numeric, {len(na)} NA, {sum(c[4] < 0.05 for c in num)} below 0.05")

print("\n2. Printed p-values greater than 1 (a p-value cannot exceed 1).")
for c in cells:
    if c[4] is not None and c[4] > 1:
        print(f"   {c[0]}, {c[1]}, {c[2]}: '{c[3]}' = {c[4]}")

print("\n3. H symbol against the printed p-value ('+' should mean p < 0.05, '-' p >= 0.05 or NA).")
for c in cells:
    if c[4] is None:
        continue
    if (c[6] == "+") != (c[4] < 0.05):
        print(f"   {c[0]}, {c[1]}, {c[2]}: p = '{c[3]}', H = '{c[6]}'")

print("\n4. Exponents of the non-significant ('-') numeric p-values.")
for ts in (("Table 12", "Table 13"), ("Table 16", "Table 17")):
    ex = {}
    for c in cells:
        if c[0] in ts and c[4] is not None and c[6] != "+":
            ex[c[5]] = ex.get(c[5], 0) + 1
    print(f"   {' and '.join(ts)}: " + ", ".join(f"E{e:+03d}: {n}" for e, n in sorted(ex.items())))

print("\n5. Range of the significant p-values (H '+' and p < 0.05) in each column.")
for t in TABLES:
    for comp in dict.fromkeys(c[2] for c in cells if c[0] == t):
        v = [c[4] for c in cells if c[0] == t and c[2] == comp and c[6] == "+" and c[4] is not None and c[4] < 0.05]
        if v:
            print(f"   {t:8s} {comp:18s} n={len(v):2d}  min {min(v):.2E}  max {max(v):.2E}")

print("\n6. Comparisons per table: Tables 12 and 13 print 7 comparisons each "
      f"({len({c[2] for c in cells if c[0] == 'Table 12'})} and "
      f"{len({c[2] for c in cells if c[0] == 'Table 13'})} found); Tables 16 and 17 print 4 each.")
