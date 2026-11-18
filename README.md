# Reproducing data in "An enhanced opposition-based African vulture optimizer for solving engineering design problems and global optimization" with a random number generator

## Summary

- **237 of the 239 printed p-values** in Tables 12 and 13 (Wilcoxon rank-sum tests) equal the output of MATLAB's random-number generator after
  `rng(42)`: uniform draws scaled by 1.6754 × 10^k, printed to the same digits. 200 match in
  full; 37 match in their digits but are printed with a different exponent (mostly E−01).
- The two tables are two consecutive matrices from one stream, `rand(23,8)` and then
  `rand(12,8)`, filled column by column. Each has eight columns; seven are printed.
- The paper presents the values as test results: Table 12 is "The IEEE CEC2005 test functions'
  P values at the 5% significant level using the Wilcoxon rank- sum test", and the text
  concludes from them that EOBAVO "outperforms the other MAs because most of the p values are
  less than 0.05". It does not say any value was simulated.
- Every cell marked "−" (not significant) that reproduces does so only in its digits: the
  generated value is below 1.7 × 10^−4, and the printed exponent is E−01 or E+00. Two printed
  "p-values" are above 1 (3.0915 and 1.3681); both match the generator to five significant
  digits.

## Paper

Henry Blankson, Vanisree Chandran, Himadri Lala, Prabhujit Mohapatra. "An enhanced
opposition-based African vulture optimizer for solving engineering design problems and global
optimization." *Scientific Reports* 15, 33078 (2025).
[doi:10.1038/s41598-025-16630-0](https://doi.org/10.1038/s41598-025-16630-0) ·
[Europe PMC](https://europepmc.org/article/PMC/PMC12475243). Received 17 Mar 2025, accepted
18 Aug 2025, published 26 Sep 2025.

## Important

Findings discussed in this README file are presented for informational purposes only. Nothing shown or expressed is intended to be an accusation of misconduct against any party, nor should be used in place of an independent investigation by responsible authorities. We believe the material included here is accurate; however, this material has not been independently verified, audited, or tested. We cannot and do not guarantee that it is error-free. Everything here is based on publicly available information, which may be incomplete or in error. Additional information, such as raw data or clarification by the authors, could affect the information presented and any concerns expressed. So far as we know, none of the authors involved in the production of this material have any financial conflicts of interest with the research or researchers discussed.

## Tables

**Table 12**, "The IEEE CEC2005 test functions' P values at the 5% significant level using the
Wilcoxon rank- sum test", has 23 rows (functions F1–F23) and seven comparisons (SCA, PSO, WOA,
SSA, AVO, OBAVO and ROBAVO, each "vs EOBAVO"), each with a "P values" and an "H" column.
**Table 13** is the same for the 12 IEEE CEC2022 functions (CEC01–CEC12). Both are transcribed
in `table12.csv` and `table13.csv`.

What the paper says about them (section "Statistical analysis"):

- "Tables 12 and 13 present the p values at the a = 0.05% significant level, respectively. For
  two methods to be considered statistically significant, their p values must be less than
  0.05."
- "It is clear from the aforementioned tables that the proposed EOBAVO, outperforms the other
  MAs because most of the p values are less than 0.05. Also, it must be noted that NA
  represents the statistical equivalence between the various algorithms."

Methods ("Parameter/benchmark functions settings"): "Each function is said to be performed 30
times, constrained to a maximum of 500 iterations" and "The experiment was carried out using
(MATLAB R2025a, ...)". The Introduction states that "Statistical tests validated the
performance of the proposed methodology and compared it with eight of the best algorithms."
Data availability: "The datasets used and/or analysed during the current study available from
the corresponding author on reasonable request."

## Finding

```matlab
rng(42)                         % MATLAB's Mersenne Twister, seed 42
rand(524,1);                    % 524 earlier draws
T12 = rand(23,8);               % Table 12: 23 functions x 8 columns
T13 = rand(12,8);               % Table 13: 12 functions x 8 columns
% p = 1.6754e-5 * T, except Table 12 SCA and PSO (1.6754e-8) and Table 13 OBAVO (1.6754e-4)
% Table 12 prints columns 1,2,4,5,6,7,8 as SCA, PSO, WOA, SSA, AVO, OBAVO, ROBAVO
% Table 13 prints columns 1,2,3,5,6,8,4 as SCA, PSO, WOA, SSA, AVO, OBAVO, ROBAVO
sprintf('%.2E', p)
```

- **Distribution.** Each printed column is uniform on [0, 1.6754 × 10^k): k = −5 for most
  columns, −8 for SCA and PSO in Table 12 and −4 for OBAVO in Table 13. Apart from one
  exponent-changed cell (3.89E−03), every significant p-value lies below that column's ceiling
  (`checks.py`, item 5): 1.66E−05 is the largest in Table 12's ROBAVO column, 1.67E−08 in SCA.
- **The constant.** Every one of the 237 reproduced cells, including the two printed with four
  decimals, matches for any scale between 1.675395 and 1.675417; 1.6754 is the roundest value
  in that range.
- **Stream positions.** Table 12 takes draws 524–707 and Table 13 draws 708–803, column by
  column with no gap. Draws 570–592 (Table 12, third column) and 780–791 (Table 13, seventh
  column) match no printed column. The two tables do not print the
  generated columns in the same order (ROBAVO is the eighth column for Table 12 and the fourth
  for Table 13).
- **Printing.** 200 cells print the generated value exactly: mantissa and exponent, rounded to
  the printed digits. 37 cells print the generated mantissa with another exponent: 34 as E−01,
  2 as E+00 (one written "3.0915E 00"), 1 as E−03. Of these, 34 are marked "−" in the H column
  and 3 "+". The six NA cells each sit on a draw that is skipped.
- The paper does not say that any of these values were simulated.

Run `python replay.py` (NumPy) or `octave --no-gui --quiet replay.m` (MATLAB or GNU Octave).
Both compare every cell of both tables; `replay.py` ends with (`replay.m` adds "in MATLAB/Octave"):

    237 of 237 claimed p-value cells reproduced (200 in full, 37 digits only).

### Published vs generated values

"Published" is the cell as printed; "generated" is the script's value printed with the same
number of digits (`compare.csv` holds the exact values for all 245 cells). Two columns of each table
are shown; for NA cells the skipped draw is in parentheses.

**Table 12**

<table>
  <thead>
    <tr>
      <th rowspan="2">Func</th>
      <th colspan="2">SSA vs EOBAVO (P values)</th>
      <th colspan="2">ROBAVO vs EOBAVO (P values)</th>
    </tr>
    <tr>
      <th>published</th><th>generated</th><th>published</th><th>generated</th>
    </tr>
  </thead>
  <tbody>
    <tr><td align="center">F1</td><td align="right">1.02E−06</td><td align="right">1.02E−06</td><td align="right">9.33E−06</td><td align="right">9.33E−06</td></tr>
    <tr><td align="center">F2</td><td align="right">4.64E−06</td><td align="right">4.64E−06</td><td align="right">9.58E−06</td><td align="right">9.58E−06</td></tr>
    <tr><td align="center">F3</td><td align="right">1.35E−05</td><td align="right">1.35E−05</td><td align="right">4.69E−01</td><td align="right">4.69E−06</td></tr>
    <tr><td align="center">F4</td><td align="right">1.25E−05</td><td align="right">1.25E−05</td><td align="right">1.29E−01</td><td align="right">1.29E−05</td></tr>
    <tr><td align="center">F5</td><td align="right">3.0915E 00</td><td align="right">3.0915E−06</td><td align="right">3.13E−01</td><td align="right">3.13E−06</td></tr>
    <tr><td align="center">F6</td><td align="right">3.51E−06</td><td align="right">3.51E−06</td><td align="right">5.42E−06</td><td align="right">5.42E−06</td></tr>
    <tr><td align="center">F7</td><td align="right">6.21E−06</td><td align="right">6.21E−06</td><td align="right">7.13E−06</td><td align="right">7.13E−06</td></tr>
    <tr><td align="center">F8</td><td align="right">8.12E−06</td><td align="right">8.12E−06</td><td align="right">8.50E−06</td><td align="right">8.50E−06</td></tr>
    <tr><td align="center">F9</td><td align="right">1.04E−05</td><td align="right">1.04E−05</td><td align="right">4.06E−01</td><td align="right">4.06E−06</td></tr>
    <tr><td align="center">10</td><td align="right">6.18E−06</td><td align="right">6.18E−06</td><td align="right">1.92E−01</td><td align="right">1.92E−06</td></tr>
    <tr><td align="center">F11</td><td align="right">7.75E−06</td><td align="right">7.75E−06</td><td align="right">1.02E−05</td><td align="right">1.02E−05</td></tr>
    <tr><td align="center">F12</td><td align="right">1.25E−05</td><td align="right">1.25E−05</td><td align="right">4.84E−06</td><td align="right">4.84E−06</td></tr>
    <tr><td align="center">F13</td><td align="right">6.15E−07</td><td align="right">6.15E−07</td><td align="right">9.74E−06</td><td align="right">9.74E−06</td></tr>
    <tr><td align="center">F14</td><td align="right">4.23E−06</td><td align="right">4.23E−06</td><td align="right">2.59E−06</td><td align="right">2.59E−06</td></tr>
    <tr><td align="center">F15</td><td align="right">1.20E−05</td><td align="right">1.20E−05</td><td align="right">8.06E−06</td><td align="right">8.06E−06</td></tr>
    <tr><td align="center">F16</td><td align="right">1.50E−05</td><td align="right">1.50E−05</td><td align="right">8.92E−06</td><td align="right">8.92E−06</td></tr>
    <tr><td align="center">F17</td><td align="right">8.57E−06</td><td align="right">8.57E−06</td><td align="right">8.68E−07</td><td align="right">8.68E−07</td></tr>
    <tr><td align="center">F18</td><td align="right">8.92E−01</td><td align="right">8.92E−06</td><td align="right">NA</td><td align="right">(5.64E−06)</td></tr>
    <tr><td align="center">F19</td><td align="right">1.80E−01</td><td align="right">1.80E−06</td><td align="right">NA</td><td align="right">(2.25E−06)</td></tr>
    <tr><td align="center">F20</td><td align="right">7.50E−06</td><td align="right">7.50E−06</td><td align="right">1.06E−06</td><td align="right">1.06E−06</td></tr>
    <tr><td align="center">F21</td><td align="right">8.92E−06</td><td align="right">8.92E−06</td><td align="right">1.66E−05</td><td align="right">1.66E−05</td></tr>
    <tr><td align="center">F22</td><td align="right">4.06E−01</td><td align="right">4.06E−06</td><td align="right">NA</td><td align="right">(5.40E−06)</td></tr>
    <tr><td align="center">F23</td><td align="right">4.51E−01</td><td align="right">4.51E−06</td><td align="right">1.36E−05</td><td align="right">1.36E−05</td></tr>
  </tbody>
</table>

**Table 13**

<table>
  <thead>
    <tr>
      <th rowspan="2">Func</th>
      <th colspan="2">ROBAVO vs EOBAVO (P values)</th>
      <th colspan="2">OBAVO vs EOBAVO (P values)</th>
    </tr>
    <tr>
      <th>published</th><th>generated</th><th>published</th><th>generated</th>
    </tr>
  </thead>
  <tbody>
    <tr><td align="center">CEC01</td><td align="right">3.89E−03</td><td align="right">3.89E−06</td><td align="right">8.48E−05</td><td align="right">8.48E−05</td></tr>
    <tr><td align="center">CEC02</td><td align="right">1.51E−01</td><td align="right">1.51E−05</td><td align="right">1.02E−04</td><td align="right">1.02E−04</td></tr>
    <tr><td align="center">CEC03</td><td align="right">6.43E−01</td><td align="right">6.43E−06</td><td align="right">3.03E−06</td><td align="right">3.03E−06</td></tr>
    <tr><td align="center">CEC04</td><td align="right">9.11E−06</td><td align="right">9.11E−06</td><td align="right">1.46E−04</td><td align="right">1.46E−04</td></tr>
    <tr><td align="center">CEC05</td><td align="right">1.52E−01</td><td align="right">1.52E−05</td><td align="right">1.56E−04</td><td align="right">1.56E−04</td></tr>
    <tr><td align="center">CEC06</td><td align="right">1.05E−01</td><td align="right">1.05E−05</td><td align="right">9.47E−05</td><td align="right">9.47E−05</td></tr>
    <tr><td align="center">CEC07</td><td align="right">1.96E−01</td><td align="right">1.96E−06</td><td align="right">1.17E−04</td><td align="right">1.17E−04</td></tr>
    <tr><td align="center">CEC08</td><td align="right">1.57E−05</td><td align="right">1.57E−05</td><td align="right">1.55E−04</td><td align="right">1.55E−04</td></tr>
    <tr><td align="center">CEC09</td><td align="right">1.05E−05</td><td align="right">1.05E−05</td><td align="right">1.18E−04</td><td align="right">1.18E−04</td></tr>
    <tr><td align="center">CEC10</td><td align="right">5.61E−01</td><td align="right">5.61E−06</td><td align="right">8.56E−02</td><td align="right">2.56E−05</td></tr>
    <tr><td align="center">CEC11</td><td align="right">2.33E−01</td><td align="right">2.33E−06</td><td align="right">9.66E−05</td><td align="right">9.66E−05</td></tr>
    <tr><td align="center">CEC12</td><td align="right">1.33E−05</td><td align="right">1.33E−05</td><td align="right">1.02E−04</td><td align="right">1.02E−04</td></tr>
  </tbody>
</table>

## Supporting observations (`python checks.py`)

1. **P-values above 1.** Three printed p-values exceed 1: Table 12 F5 SSA "3.0915E 00", Table 13
   CEC06 WOA "1.3681E+00" and Table 17 CEC02 HGS "7.43E+00". The first two are the generated
   values 3.0915E−06 and 1.3681E−05 with the exponent replaced (`compare.csv`).
2. **H symbols.** Table 12 marks F6 OBAVO (2.69E−01) and F17 WOA (1.16E−01) "+" although their
   printed p-values are above 0.05. Both are generated values (2.69E−06, 1.16E−05) whose
   exponent was changed (`compare.csv`).
3. **Exponents of the non-significant values.** Of the 36 numeric "−" cells in Tables 12 and 13,
   33 are printed with E−01, 2 with E+00 and 1 with E−02.
4. **Counts.** Table 12 has 155 numeric p-values (136 below 0.05) and 6 NA; Table 13 has 84
   (65 below 0.05).

## Not explained

- **Two cells.** Table 12 F22 SCA prints "1.00E−01" where the stream gives 6.00E−09, and
  Table 13 CEC10 OBAVO prints "8.56E−02" where it gives 2.56E−05. Both are marked "−"; they may
  have been entered separately.
- **The draws not printed.** What draws 0–523 and the two unprinted columns (570–592, 780–791)
  were used for is unknown. A deep `rngdetect` screen of all 27 tables
  (`screen/article_xml_deep_screen.json`) finds nothing beyond Table 12. The Introduction's "eight of the best
  algorithms" may correspond to the eight columns per block; each table prints seven.
- **Tables 16 and 17** (rank-sum p-values against HHO, MGO, HGS and INFO) are not reproduced by
  any indexed seed or generator, as printed or as mantissas, column by column or in reading
  order (`screen/table16_inputs.csv`, `screen/table17_inputs.csv` and results).
  Their significant values lie between 1.97E−08 and 3.16E−06, and one is above 1 ("7.43E+00").

## Open checks

- The 30-run results behind Tables 12 and 13, and the code that computed the tests, are not
  published; the paper says the data are available on request.
- No earlier version of the work (preprint or thesis) was found.
- The other tables (4–11, 14, 15, 18–27) were checked only by the screen (no match).

## Status

- Found with `rngdetect` version 0.1.0 (Europe PMC table screen, 2026-11-08).
- Reviewer verdict: *pending*.
- The authors and the journal have not been contacted.
- This repository documents a reproducible numerical match and does not establish how or why
  the values entered the paper.

## About this reproduction

This repository documents one paper. A short script reproduces values that the paper presents
as data or results exactly from a standard random-number generator with a well-known seed. The
scripts are self-contained (NumPy, and MATLAB/GNU Octave or R where the authors probably used
that language), so you do not need to trust any detection tool: run them and compare the output
with the published values.

The match was replayed independently and reviewed against the paper's text. The scripts and
this write-up were prepared with AI assistance (Claude Opus 5.5); `replay.py` fails unless every
cell it reports as reproduced equals the published value, and any published cell that does not
reproduce is listed under "Not explained".

**Reading it.** A reproduced column shows that the published numbers equal a generator's
output. It does not show how they got there. There can be innocent explanations, such as a
placeholder table left in by mistake, a disclosed simulation we missed, or undisclosed
anonymisation. The sections above state what the paper says about the values and what is still
unexplained.

## Technical notes

- MATLAB's `rng(42); rand` is the Mersenne Twister MT19937 seeded with 42; its doubles are
  bit-identical to NumPy's `np.random.RandomState(42).random_sample()`, which `replay.py` uses.
- "Digits only": the generated value, written with the cell's number of mantissa decimals, has
  the printed mantissa but a different exponent. `rand(n,8)` is column-major, so column j of a
  block is draws start + (j−1)·n to start + j·n − 1.
- The kit below reads only the mantissas of 11 cells (3.13 for "3.13E−01") and uses the screen's
  fitted scale 16.756; the 237 cells together need 1.675395 to 1.675417 (times 10^k).

<!-- rngdetect-kit:start -->
## Generator details

Every block the `rngdetect` screen matched in this paper, with the call that regenerates it.
`rngdetect_replay_kit/` replays each block in a fresh session and checks it cell by cell against the
published values (`published_values.csv` gives each value's sheet and cell). The kit is
written automatically from the screen's fits and covers only those blocks; the sections above
cover the rest of the reproduction.

| block | where | Python (NumPy) | MATLAB / R | stream positions | values reproduced |
|---|---|---|---|---|---|
| F1B1 | Table 12, column 'ROBAVO vs EOBAVO / P values' | `np.random.seed(42)`, then `0 + 16.756 * np.random.random_sample(701)` | `rng(42)`, then `0 + 16.756 * rand(701, 1)` | 689–700 | 11 of 11 |

- **Stream positions** are 0-based draws after seeding. A block starting at position *k* takes
  the values that follow the first *k* draws; the code draws through the block's last position
  and keeps the block's slice (see `replay.py`).
- **Consecutive blocks.** Blocks under one seed whose positions follow on from each other are
  consistent with one run of the generator drawing them in order.
- **MATLAB.** `rng(seed); rand` gives the same stream as NumPy's `RandomState(seed).random_sample`;
  `rng('default')` is seed 5489. `replay.m` runs in MATLAB and in GNU Octave (Octave loads the
  MT19937 state file).
<!-- rngdetect-kit:end -->

## Files

| file | contents |
|---|---|
| `table12.csv`, `table13.csv` | Tables 12 and 13 as printed (the reproduced p-values) |
| `table16.csv`, `table17.csv` | Tables 16 and 17 as printed (not reproduced; used by `checks.py`) |
| `replay.py` | regenerates Tables 12 and 13 with NumPy, compares every cell, writes `compare.csv`; exits non-zero on any unexpected mismatch |
| `replay.m`, `mt19937_seed42_state.txt` | the same recipe in MATLAB / GNU Octave |
| `checks.py` | checks that need no generator: p-values above 1, H symbols, exponents, column ranges |
| `compare.csv` | one row per cell: published, generated (exact), diff, generated as printed |
| `screen/` | `rngdetect` screen inputs and results for Tables 16 and 17 and for all tables of the article |
| `rngdetect_replay_kit/` | the `rngdetect` replay kit: `published_values.csv` (each matched value with its sheet and cell), `replay.py`, `replay.m` (MATLAB/Octave), and the `compare.csv` they write |

## Run

```
pip install -r requirements.txt
python replay.py
python checks.py
octave --no-gui --quiet replay.m
cd rngdetect_replay_kit && python replay.py && octave --no-gui --quiet replay.m
```

**Funding stated** (Funding). "Open access funding provided by Vellore Institute of Technology."
