"""Consistency checks for Inamuddin & Kashmery 2019 (Sci Rep 9:9877), Tables 3-6 and S1-S4.

Observations 1-3 and 6-8 use only the transcribed tables (and figure_comparison.csv, written by
make_overlays.py). Observations 4 and 5 examine the stream positions and use NumPy's
RandomState(5489), the stream replay.py uses.
"""

import csv
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
VOLTS = ["0 V", "0.5 V", "1.0 V", "1.5 V", "2.0 V", "2.5 V", "3.0 V", "3.5 V", "4.0 V", "4.5 V", "5.0 V"]
BASE = {"Table S1": "Table 4", "Table S2": "Table 4", "Table S3": "Table 3", "Table S4": "Table 3"}
GROUPS = {"0-0.5 V": VOLTS[0:2], "1.0-4.0 V": VOLTS[2:9], "4.5-5.0 V": VOLTS[9:11]}

base, sup, text = {}, {}, {}
for r in csv.DictReader(open(HERE / "tables_3_4.csv")):
    base.setdefault(r["table"], []).append([float(r[v]) for v in VOLTS])
for r in csv.DictReader(open(HERE / "supplementary_tables_s1_s4.csv")):
    sup.setdefault(r["table"], []).append([float(r[v]) for v in VOLTS])
    for v in VOLTS:
        text[r["table"], r["Deflection (mm)"], v] = r[v]
base = {k: np.array(x) for k, x in base.items()}
sup = {k: np.array(x) for k, x in sup.items()}

print("1. Every supplementary cell is at least the trial-1 cell of the same row and voltage.")
inc = {t: sup[t] - base[BASE[t]] for t in sup}
n_ge = sum(int((d >= 0).sum()) for d in inc.values())
print(f"   {n_ge} of 440 cells are >= the matching cell of Table 3 or 4 (S1, S2: Table 4; S3, S4: Table 3).")
for g, cols in GROUPS.items():
    idx = [VOLTS.index(v) for v in cols]
    print(f"   increment over trial 1 at {g}: " + ", ".join(
        f"{t} {inc[t][:, idx].min():.4f}-{inc[t][:, idx].max():.4f} mm" for t in sup))
z = [sup[t][:, 0] for t in sup]
print(f"   At 0 V, Tables 3 and 4 print 0 in all 20 rows; Tables S1-S4 print {min(x.min() for x in z):.4f}-"
      f"{max(x.max() for x in z):.4f} mm (40 of 40 cells non-zero: {sum(int((x > 0).sum()) for x in z)}).")

print("2. Round-looking cells are ordinary generated cells.")
cmp_rows = {(r["table"], r["Deflection (mm)"]): r for r in csv.DictReader(open(HERE / "compare.csv"))}
for t, d, v in [("Table S2", "d7", "2.0 V"), ("Table S2", "d7", "2.5 V"), ("Table S4", "d4", "1.5 V")]:
    g = float(cmp_rows[t, d][f"{v}_generated"])
    print(f"   {t} {d} {v}: printed '{text[t, d, v]}', generated {g!r} (rounds to {g:.4f})")
print("   The supplement drops trailing zeros elsewhere (e.g. Table S1 d2 1.0 V printed '0.966'), but prints")
print("   these two with zeros ('3.0000', '3.600').")

print("3. The 4.5 V and 5.0 V columns stay in narrow bands, as an increment of at most 0.2 mm implies.")
for t in sup:
    print(f"   {t}: 4.5 V {sup[t][:, 9].min():.4f}-{sup[t][:, 9].max():.4f}, 5.0 V {sup[t][:, 10].min():.4f}-"
          f"{sup[t][:, 10].max():.4f} mm; 4.0 V {sup[t][:, 8].min():.4f}-{sup[t][:, 8].max():.4f} mm")
lower = sum(int((sup[t][:, 9] < sup[t][:, 8]).sum()) for t in sup)
lower34 = sum(int((base[t][:, 9] < base[t][:, 8]).sum()) for t in base)
print(f"   In {lower} of 40 rows of Tables S1-S4 the 4.5 V deflection is smaller than the 4.0 V deflection of the")
print(f"   same row; in Tables 3 and 4 this happens in {lower34} of 20 rows.")

# ---- stream positions ---------------------------------------------------------------------
u = np.random.RandomState(5489).random_sample(4000)


def run_from(p):
    """One run of the routine from stream position p: returns (multipliers, rejected, block start)."""
    cs, rej = [], []
    for k, lo in [(0.8, 0.7), (4.1, 4.0), (0.2, 0.1)]:
        r = []
        while k * u[p] < lo:
            r.append(k * u[p])
            p += 1
        cs.append(k * u[p])
        rej.append(r)
        p += 1
    return cs, rej, p


print("4. The draws between tables fit three rejection loops (0.8*u until >= 0.7, 4.1*u until >= 4.0,")
print("   0.2*u until >= 0.1), run 21 times from draw 0.")
p, starts, acc, rej_all = 0, [], [[], [], []], [[], [], []]
for run in range(21):
    cs, rej, p = run_from(p)
    starts.append(p)
    for k in range(3):
        acc[k].append(cs[k])
        rej_all[k] += rej[k]
    p += 110
print(f"   110-draw blocks start at draws {starts}")
print("   Tables S1, S2, S3, S4 start at draws 2265, 2389, 3095, 3219 = runs "
      f"{[starts.index(s) + 1 for s in (2265, 2389, 3095, 3219)]}.")
for k, (name, lo) in enumerate([("0.8*u", 0.7), ("4.1*u", 4.0), ("0.2*u", 0.1)]):
    print(f"   {name}: {len(rej_all[k])} values rejected (largest {max(rej_all[k]):.6f}), {len(acc[k])} accepted "
          f"(smallest {min(acc[k]):.6f}); the threshold {lo} lies between them.")

print("5. How much of the run structure the positions pin down.")
n_land = 0
for s in range(0, 2200):
    p = s
    while p < 2265:
        _, _, p = run_from(p)
        if p != 2265:
            p += 110
    n_land += p == 2265
print(f"   Starting the routine at any of the {n_land} of 2200 positions 0-2199 also gives a block at draw 2265,")
print("   because a rejection loop absorbs a shifted start. So the positions confirm the routine between the")
print("   tables, but not that runs 1-13 were the same routine.")
print(f"   Between Table S2 (run 15) and Table S3 (run 20), runs 16-19 fill draws 2499-{starts[19] - 1} with their blocks at "
      f"{starts[15:19]}.")

print("6. The trial means do not follow Figure 7's trial curves (figure_comparison.csv, from make_overlays.py).")
fc = list(csv.DictReader(open(HERE / "figure_comparison.csv")))
for p in ("a", "b"):
    t1 = [r for r in fc if r["panel"] == p and "trial 1" in r["series"] and r["agrees"] != ""]
    ss = [r for r in fc if r["panel"] == p and "Table S" in r["series"] and r["agrees"] != ""]
    gaps = [abs(float(r["diff_mm"])) for r in ss]
    print(f"   panel {p}: trial-1 means on 'Forward behaviour' at {sum(int(r['agrees']) for r in t1)} of {len(t1)} readable "
          f"voltages; Table S means on the paired curve at {sum(int(r['agrees']) for r in ss)} of {len(ss)}, "
          f"gaps {min(gaps):.2f}-{max(gaps):.2f} mm")
near = [r for r in fc if "Table S" in r["series"] and r["nearest_diff_mm"] != "" and float(r["nearest_diff_mm"]) <= 0.15]
print(f"   Table S means within 0.15 mm of any coloured curve: {len(near)} ("
      + "; ".join(f"{r['series']} {r['voltage']} on '{r['nearest_curve']}'" for r in near) + ")")
up = [r for r in fc if "Table S" in r["series"] and r["voltage"] in VOLTS[2:9] and r["diff_mm"] != ""]
print(f"   At 1.0-4.0 V the Table S mean is above its paired curve at {sum(float(r['diff_mm']) > 0 for r in up)} of {len(up)} "
      "readable points; at 0 and 0.5 V it is below at "
      f"{sum(float(r['diff_mm']) < 0 for r in fc if 'Table S' in r['series'] and r['voltage'] in VOLTS[:2] and r['diff_mm'] != '')}"
      " of 8.")

for p in ("a", "b"):
    fwd = {r["voltage"]: float(r["curve_read_mm"]) for r in fc
           if r["panel"] == p and "trial 1" in r["series"] and r["curve_read_mm"] != ""}
    for curve in ("Trial 1", "Trial 2"):
        d = [float(r["curve_read_mm"]) - fwd[r["voltage"]] for r in fc if r["panel"] == p
             and r["paired_curve"] == curve and r["curve_read_mm"] != "" and r["voltage"] in VOLTS[:9]
             and r["voltage"] in fwd]
        print(f"   panel {p}: '{curve}' curve minus 'Forward behaviour' curve at 0-4.0 V: {min(d):.2f}-{max(d):.2f} mm")
for t in sup:
    print(f"   {t} 4.0 V spread: {np.ptp(sup[t][:, 8]):.2f} mm")

print("7. Tables 5 and 6 (force): the printed mean equals the mean of the 5 V column; the printed SD does not.")
F5 = [4.1111, 4.06308, 4.15618, 3.94352, 4.04348, 4.11992, 4.05328, 4.1013, 3.90628, 4.1503]
F6 = [2.94490, 2.95176, 2.77732, 2.36180, 2.70088, 2.72832, 2.31672, 2.33730, 2.69010, 2.87532]
for name, x, m, sd in [("Table 5", F5, "4.06484", "0.525"), ("Table 6", F6, "2.6684", "0.734")]:
    x = np.array(x)
    print(f"   {name}: printed mean {m}, SD {sd}; 5 V column mean {x.mean():.6f}, SD {x.std(ddof=1):.4f} (n-1), "
          f"{x.std():.4f} (n)")

print("8. Count of repeats: the text says the deflection experiment \"was repeated for 3 × 10 (30) times\";")
print(f"   Tables 3/4 (trial 1) plus Tables S1-S4 hold {len(base['Table 3'])} + {len(sup['Table S3'])} + "
      f"{len(sup['Table S4'])} = 30 rows per membrane.")
