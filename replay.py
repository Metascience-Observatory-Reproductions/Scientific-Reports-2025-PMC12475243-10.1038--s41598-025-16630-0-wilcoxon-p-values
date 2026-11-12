"""Regenerate the Wilcoxon rank-sum p-values of Tables 12 and 13 of PMC12475243 from MATLAB's
rng(42) stream (identical to NumPy's np.random.RandomState(42).random_sample).

Paper: Blankson H., Chandran V., Lala H., Mohapatra P. "An enhanced opposition-based African
vulture optimizer for solving engineering design problems and global optimization",
Scientific Reports 15, 33078 (2025). https://doi.org/10.1038/s41598-025-16630-0

Recipe (MATLAB, see replay.m):
    rng(42); rand(524,1);          % 524 earlier draws
    T12 = rand(23,8);              % Table 12: 23 functions x 8 comparisons, column by column
    T13 = rand(12,8);              % Table 13: 12 functions x 8 comparisons
    p   = 1.6754 * 10^k * T        % k = -8 (Table 12 SCA, PSO), -4 (Table 13 OBAVO), else -5
printed as %.2E. Table 12 column 3 and Table 13 column 7 are drawn but not printed.

Each printed cell is compared with the generated value formatted the same way (same number of
mantissa decimals). A cell is reproduced "in full" when mantissa and exponent agree, and
"digits only" when the mantissa agrees but the printed exponent differs (the paper prints
most non-significant p-values with exponent E-01). NA cells take a draw but print no number.
Writes compare.csv; exits non-zero unless every cell other than the two listed in
NOT_REPRODUCED reproduces.

Run:  python replay.py      (needs only numpy)
"""

import csv
import re
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
SCALE = 1.6754

# printed column -> (column of the rand(n,8) block, exponent k)
LAYOUT = {
    "table12": dict(rows=23, start=524, cols={
        "SCA vs EOBAVO": (1, -8), "PSO vs EOBAVO": (2, -8),   # column 3: drawn, not printed
        "WOA vs EOBAVO": (4, -5), "SSA vs EOBAVO": (5, -5), "AVO vs EOBAVO": (6, -5),
        "OBAVO vs EOBAVO": (7, -5), "ROBAVO vs EOBAVO": (8, -5)}),
    "table13": dict(rows=12, start=708, cols={
        "SCA vs EOBAVO": (1, -5), "PSO vs EOBAVO": (2, -5), "WOA vs EOBAVO": (3, -5),
        "ROBAVO vs EOBAVO": (4, -5), "SSA vs EOBAVO": (5, -5), "AVO vs EOBAVO": (6, -5),
        "OBAVO vs EOBAVO": (8, -4)}),                          # column 7: drawn, not printed
}
NOT_REPRODUCED = {("table12", "F22", "SCA vs EOBAVO"), ("table13", "CEC10", "OBAVO vs EOBAVO")}

# --- the generating recipe ------------------------------------------------------------------
rs = np.random.RandomState(42)          # MATLAB rng(42); rand
rs.random_sample(524)                    # draws 0-523: not tied to any printed value
blocks = {}
for t in ("table12", "table13"):
    n = LAYOUT[t]["rows"]
    blocks[t] = rs.random_sample(8 * n).reshape(8, n).T     # MATLAB rand(n,8) is column-major


def parse(text):
    """'4.69E−01' -> ('4.69', -1); '3.0915E 00' -> ('3.0915', 0); 'NA' -> None."""
    s = text.replace("−", "-").replace(" ", "")
    m = re.fullmatch(r"(\d+\.\d+)E([+-]?\d+)", s)
    return (m.group(1), int(m.group(2))) if m else None


n_claimed = n_ok = 0
out, tally, bad = [], {"full": 0, "digits": 0, "NA": 0, "not reproduced": 0}, []
for t, lay in LAYOUT.items():
    rows = list(csv.DictReader(open(HERE / f"{t}.csv", encoding="utf-8")))
    func_col = list(rows[0])[0]
    for name, (j, k) in lay["cols"].items():
        for i, r in enumerate(rows):
            pos = lay["start"] + (j - 1) * lay["rows"] + i
            u = blocks[t][i, j - 1]
            gen = SCALE * 10.0 ** k * u
            cell = r[f"{name} P values"]
            p = parse(cell)
            row = {"table": t.replace("table", "Table "), "function": r[func_col], "comparison": name,
                   "H": r[f"{name} H"], "stream_position": pos, "cell_text": cell}
            if p is None:
                kind = "NA"
                row.update(published="NA", generated=repr(float(gen)), diff="", generated_as_printed="")
            else:
                mant, e = p
                d = len(mant.split(".")[1])
                gs = f"{gen:.{d}E}"
                gm, ge = gs.split("E")
                pub = float(f"{mant}E{e}")
                diff = pub - gen
                row.update(published=repr(pub), generated=repr(float(gen)),
                           diff="0" if diff == 0 else f"{diff:.2e}", generated_as_printed=gs)
                if gm == mant and int(ge) == e:
                    kind = "full"
                elif gm == mant:
                    kind = "digits"
                else:
                    kind = "not reproduced"
                expect_miss = (t, r[func_col], name) in NOT_REPRODUCED
                if not expect_miss:
                    n_claimed += 1
                    n_ok += kind != "not reproduced"
                if (kind == "not reproduced") != expect_miss:
                    bad.append((t, r[func_col], name, cell, gs))
            tally[kind] += 1
            out.append({**row, "kind": kind})

with open(HERE / "compare.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, ["table", "function", "comparison", "H", "stream_position", "cell_text",
                           "published", "generated", "diff", "generated_as_printed"], extrasaction="ignore")
    w.writeheader()
    w.writerows(out)

for t in ("Table 12", "Table 13"):
    ks = {}
    for r in out:
        if r["table"] == t:
            ks[r["kind"]] = ks.get(r["kind"], 0) + 1
    print(f"{t}: {sum(v for k, v in ks.items() if k != 'NA')} numeric cells ({ks.get('full', 0)} in full, "
          f"{ks.get('digits', 0)} digits only, {ks.get('not reproduced', 0)} not reproduced), {ks.get('NA', 0)} NA")
print(f"in full (mantissa and exponent): {tally['full']}")
print(f"digits only (mantissa reproduced, exponent printed differently): {tally['digits']}")
print(f"NA cells (a draw is taken, no number printed): {tally['NA']}")
print(f"not reproduced (expected {len(NOT_REPRODUCED)}): {tally['not reproduced']}")
for b in bad:
    print("UNEXPECTED:", b)

# where the cells that reproduce only as digits sit, by the table's H symbol
kinds = {}
for r in out:
    if r["cell_text"] == "NA":
        kd = "NA"
    else:
        pm, pe = parse(r["cell_text"])
        gm, ge = r["generated_as_printed"].split("E")
        kd = "full" if (gm == pm and int(ge) == pe) else "digits" if gm == pm else "not reproduced"
    kinds[(kd, r["H"])] = kinds.get((kd, r["H"]), 0) + 1
print("\nH symbol x outcome: " + "; ".join(f"H '{h}' {kd}: {n}" for (kd, h), n in sorted(kinds.items())))
exps = {}
for r in out:
    if r["cell_text"] != "NA":
        pm, pe = parse(r["cell_text"])
        gm, ge = r["generated_as_printed"].split("E")
        if gm == pm and int(ge) != pe:
            exps[pe] = exps.get(pe, 0) + 1
print("printed exponent of the digits-only cells: " + ", ".join(f"E{e:+03d}: {n}" for e, n in sorted(exps.items())))

# the range of the constant SCALE that reproduces every claimed cell (mantissa digits)
cells = [(parse(r["cell_text"]), float(r["generated"]) / SCALE) for r in out
         if r["cell_text"] != "NA" and (r["table"].replace("Table ", "table"), r["function"], r["comparison"]) not in NOT_REPRODUCED]
grid = np.round(np.arange(1.6740, 1.6770, 1e-6), 6)
allok = np.ones(grid.size, bool)
for (mant, e), base in cells:
    d = len(mant.split(".")[1])
    x = grid * base
    ex = np.floor(np.log10(x))
    m = np.round(x / 10.0 ** ex, d)
    m = np.where(m >= 10, m / 10, m)
    allok &= np.abs(m - float(mant)) < 1e-9
print(f"constants that reproduce all {len(cells)} claimed cells: {grid[allok].min():.6f} to {grid[allok].max():.6f} (step 1e-6); used: {SCALE}")
print(f"\n{n_ok} of {n_claimed} claimed p-value cells reproduced ({tally['full']} in full, {tally['digits']} digits only).")
sys.exit(1 if bad else 0)
