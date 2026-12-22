"""Regenerate Supplementary Tables S1-S4 of Inamuddin & Kashmery 2019 and compare every cell.

One stream: the Mersenne Twister seeded with 5489 (MATLAB's default stream, identical to
NumPy's legacy RandomState(5489).random_sample()), read from draw 0 in order. The same
routine is run 21 times. Each run
  1. draws three multipliers by rejection: c_low = 0.8*u until >= 0.7,
     c_mid = 4.1*u until >= 4.0, c_high = 0.2*u until >= 0.1;
  2. draws a 10 x 11 matrix U column by column (MATLAB's rand(10, 11));
  3. adds base + U .* [c_low c_low c_mid x 7 c_high c_high] and rounds to 4 decimals.
Runs 14 and 15 match Tables S1 and S2 (base: the article's Table 4, PVDF/SGO/Pt);
runs 20 and 21 match Tables S3 and S4 (base: Table 3, PVDF/SGO/PPy/Pt).

Writes compare.csv and exits non-zero unless all 440 cells are reproduced.
"""

import csv
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
VOLTS = ["0 V", "0.5 V", "1.0 V", "1.5 V", "2.0 V", "2.5 V", "3.0 V", "3.5 V", "4.0 V", "4.5 V", "5.0 V"]
RUNS = {14: ("Table S1", "Table 4"), 15: ("Table S2", "Table 4"),
        20: ("Table S3", "Table 3"), 21: ("Table S4", "Table 3")}

u = np.random.RandomState(5489).random_sample(4000)   # MATLAB: rng('default'); rand
pos = 0


def rand():
    global pos
    pos += 1
    return u[pos - 1]


def rejection(k, lo):
    while True:
        c = k * rand()
        if c >= lo:
            return c


base = {}
for r in csv.DictReader(open(HERE / "tables_3_4.csv")):
    base.setdefault(r["table"], []).append([float(r[v]) for v in VOLTS])
pub = {}
for r in csv.DictReader(open(HERE / "supplementary_tables_s1_s4.csv")):
    pub.setdefault(r["table"], []).append([r[v] for v in VOLTS])

gen, info = {}, {}
for run in range(1, 22):
    c_low, c_mid, c_high = rejection(0.8, 0.7), rejection(4.1, 4.0), rejection(0.2, 0.1)
    first = pos
    U = np.array([rand() for _ in range(110)]).reshape(11, 10).T   # column by column
    if run in RUNS:
        sup, b = RUNS[run]
        C = np.array([c_low, c_low] + [c_mid] * 7 + [c_high, c_high])
        gen[sup] = np.array(base[b]) + U * C
        info[sup] = (run, b, first, pos - 1, c_low, c_mid, c_high)

out, n_ok, n, worst = [], 0, 0, 0.0
for sup, (run, b, first, last, *cs) in info.items():
    k = 0
    for i in range(10):
        row = {"table": sup, "Deflection (mm)": f"d{i + 1}", "base_table": b}
        for j, v in enumerate(VOLTS):
            g = float(gen[sup][i, j])
            p = float(pub[sup][i][j])
            ok = round(g, 4) == p and abs(p - g) <= 5e-5
            k += ok
            worst = max(worst, abs(p - g))
            d = p - g
            row[f"{v}_published"] = pub[sup][i][j]
            row[f"{v}_generated"] = repr(g)
            row[f"{v}_diff"] = "0" if d == 0 else f"{d:.2e}"
        out.append(row)
    n_ok += k
    n += 110
    print(f"{sup} (run {run}, base {b}): draws {first}-{last}, multipliers "
          f"{cs[0]:.6f} / {cs[1]:.6f} / {cs[2]:.6f}: {k} of 110 cells reproduced")

with open(HERE / "compare.csv", "w", newline="") as f:
    w = csv.DictWriter(f, list(out[0]))
    w.writeheader()
    w.writerows(out)
print(f"largest |published - generated|: {worst:.4e} (half a printed step is 5e-05)")
print(f"{n_ok} of {n} published cells reproduced to the printed 4 decimals.")
sys.exit(0 if n_ok == n else 1)
