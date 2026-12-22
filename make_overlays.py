"""Draw the tables' trial means on the published Figure 7 and compare them with its curves.

Figure 7 ("Voltage versus deflection hysteresis behaviour of (a) PVDF/SGO/Pt and (b)
PVDF/SGO/PPy/Pt ionic polymer metal composite actuator") is one raster image in the article
PDF (sources/10.1038--s41598-019-46305-6.pdf, page 7, 1650 x 612 pixels). Each panel plots
four curves from -5 to 5 V: "Forward behaviour" (red), "Trial 1" (blue), "Trial 2" (green) and
"Compensated by PID" (black, dashed). The text says: "the average value of each 10
experiments were taken as one trial at multiple repeats and plotted as shown in Fig. 7".

For the voltages of the tables (0-5 V) this script
- recomputes the mean of the 10 experiments per voltage for Tables 3 and 4 (trial 1) and for
  Supplementary Tables S1-S4 (trials 2 and 3; every cell reproduced by replay.py);
- reads each coloured curve's height at each voltage from the image (mean row of the pixels
  of that colour within 3 pixels of the voltage's grid column, inside the plot area);
- writes figure_comparison.csv and overlays/figure_7_overlay.png.

Axis calibration comes only from the figure's own labelled grid lines (pixel positions in the
embedded image, measured as the centre columns/rows of the grey grid lines).
"""

import csv
from pathlib import Path

import fitz  # PyMuPDF
import matplotlib
import numpy as np

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402

HERE = Path(__file__).resolve().parent
PDF = HERE / "sources" / "10.1038--s41598-019-46305-6.pdf"
VOLTS = ["0 V", "0.5 V", "1.0 V", "1.5 V", "2.0 V", "2.5 V", "3.0 V", "3.5 V", "4.0 V", "4.5 V", "5.0 V"]
V = np.arange(11) * 0.5

# --- calibration: labelled grid lines of the embedded image (pixels) --------------------
CAL = {
    # panel a: x grid lines labelled "-5" and "5"; y grid lines labelled "10" and "-10"
    "a": dict(x_tick=(-5.0, 5.0), x_px=(56.0, 819.0), y_tick=(10.0, -10.0), y_px=(52.5, 545.5)),
    # panel b: x grid lines labelled "-5" and "5"; y grid lines labelled "10" and "-10"
    "b": dict(x_tick=(-5.0, 5.0), x_px=(874.0, 1638.0), y_tick=(10.0, -10.0), y_px=(111.0, 485.5)),
}
CHECK_TICKS = False      # True draws calibration marks at every labelled tick
PLOT_TOP = {"a": 35, "b": 29}   # pixel row of the top edge of each plot frame
TOL_MM = 0.15            # agreement tolerance; 1 pixel = 0.041 mm (a), 0.053 mm (b)
CURVES = {"Forward behaviour": "red", "Trial 1": "blue", "Trial 2": "green"}
PANELS = {   # series: (table, curve it is paired with)
    "a": [("Table 4 (trial 1)", "Forward behaviour"), ("Table S1 (trial 2)", "Trial 1"),
          ("Table S2 (trial 3)", "Trial 2")],
    "b": [("Table 3 (trial 1)", "Forward behaviour"), ("Table S3 (trial 2)", "Trial 1"),
          ("Table S4 (trial 3)", "Trial 2")],
}
TITLE = {"a": "(a) PVDF/SGO/Pt", "b": "(b) PVDF/SGO/PPy/Pt"}


def x_px(p, v):
    c = CAL[p]
    return c["x_px"][0] + (np.asarray(v) - c["x_tick"][0]) * (c["x_px"][1] - c["x_px"][0]) / (c["x_tick"][1] - c["x_tick"][0])


def y_px(p, mm):
    c = CAL[p]
    return c["y_px"][0] + (np.asarray(mm) - c["y_tick"][0]) * (c["y_px"][1] - c["y_px"][0]) / (c["y_tick"][1] - c["y_tick"][0])


def mm_of(p, py):
    c = CAL[p]
    return c["y_tick"][0] + (py - c["y_px"][0]) * (c["y_tick"][1] - c["y_tick"][0]) / (c["y_px"][1] - c["y_px"][0])


# --- the figure -------------------------------------------------------------------------
doc = fitz.open(PDF)
page = doc[6]
assert "Figure 7." in page.get_text()
xref = [im[0] for im in page.get_images() if (im[2], im[3]) == (1650, 612)][0]
pix = fitz.Pixmap(doc, xref)
img = np.frombuffer(pix.samples, dtype=np.uint8).reshape(pix.height, pix.width, pix.n)[:, :, :3]
R, G, B = (img[:, :, k].astype(int) for k in range(3))
MASK = {"red": (R > 200) & (G < 110) & (B < 90),
        "blue": (B > 200) & (R < 90) & (G < 120),
        "green": (G > 110) & (R < 90) & (B < 90)}

# --- the tables' means --------------------------------------------------------------------
t34 = list(csv.DictReader(open(HERE / "tables_3_4.csv")))
sup = list(csv.DictReader(open(HERE / "supplementary_tables_s1_s4.csv")))
cmp_rows = list(csv.DictReader(open(HERE / "compare.csv")))
reproduced = {(r["table"], r["Deflection (mm)"], v) for r in cmp_rows for v in VOLTS
              if abs(float(r[f"{v}_published"]) - float(r[f"{v}_generated"])) <= 5e-5 + 1e-12}
means, n_rep = {}, {}
for name in ["Table 3", "Table 4"]:
    rows = [r for r in t34 if r["table"] == name]
    means[f"{name} (trial 1)"] = np.array([np.mean([float(r[v]) for r in rows]) for v in VOLTS])
for name, trial in [("Table S1", 2), ("Table S2", 3), ("Table S3", 2), ("Table S4", 3)]:
    rows = [r for r in sup if r["table"] == name]
    means[f"{name} (trial {trial})"] = np.array([np.mean([float(r[v]) for r in rows]) for v in VOLTS])
    n_rep[name] = sum((name, r["Deflection (mm)"], v) in reproduced for r in rows for v in VOLTS)

# --- read the published curves ------------------------------------------------------------
read = {}
for p in CAL:
    top = PLOT_TOP[p] + 2                            # just inside the plot frame
    bottom = int(y_px(p, -0.6))                      # the tables' range: 0-15 mm
    for curve, colour in CURVES.items():
        vals = []
        for v in V:
            x = int(round(float(x_px(p, v))))
            ys, _ = np.nonzero(MASK[colour][top:bottom, max(x - 3, 0):x + 4])
            vals.append(float(mm_of(p, ys.mean() + top)) if len(ys) else float("nan"))
        read[p, curve] = np.array(vals)

out = []
for p, pairs in PANELS.items():
    for series, curve in pairs:
        for k, v in enumerate(VOLTS):
            mv, cv = means[series][k], read[p, curve][k]
            others = [(abs(mv - read[p, c][k]), c) for c in CURVES if read[p, c][k] == read[p, c][k]]
            near = min(others) if others else (float("nan"), "")
            out.append({"panel": p, "series": series, "voltage": v, "table_mean_mm": f"{mv:.4f}",
                        "paired_curve": curve, "curve_read_mm": "" if cv != cv else f"{cv:.2f}",
                        "diff_mm": "" if cv != cv else f"{mv - cv:+.2f}",
                        "agrees": "" if cv != cv else int(abs(mv - cv) <= TOL_MM),
                        "nearest_curve": near[1], "nearest_diff_mm": "" if near[0] != near[0] else f"{near[0]:.2f}"})
with open(HERE / "figure_comparison.csv", "w", newline="") as f:
    w = csv.DictWriter(f, list(out[0]))
    w.writeheader()
    w.writerows(out)


def count(pred):
    rr = [o for o in out if pred(o) and o["agrees"] != ""]
    return sum(int(o["agrees"]) for o in rr), len(rr)


t_ok, t_n = count(lambda o: "trial 1" in o["series"])
s_ok, s_n = count(lambda o: "Table S" in o["series"])
s_rows = [o for o in out if "Table S" in o["series"] and o["nearest_diff_mm"] != ""]
any_ok = sum(float(o["nearest_diff_mm"]) <= TOL_MM for o in s_rows)
s_max = max(abs(float(o["diff_mm"])) for o in out if "Table S" in o["series"] and o["diff_mm"] != "")

# --- overlay ------------------------------------------------------------------------------
h, w_ = img.shape[:2]
fig, axes = plt.subplots(2, 1, figsize=(w_ / 100, 2 * h / 100 + 1.6), dpi=100)
for ax in axes:
    ax.imshow(img)
    ax.set_xlim(0, w_)
    ax.set_ylim(h, 0)
    ax.axis("off")
axes[0].set_title("Figure 7 as published", fontsize=13)
ax = axes[1]
for p, pairs in PANELS.items():
    (t1, _), (s2, _), (s3, _) = pairs
    ax.plot(x_px(p, V), y_px(p, means[t1]), "o", ms=9, mfc="none", mec="#00bfff", mew=2,
            label="Table 3 / Table 4 (trial 1) mean" if p == "a" else None)
    ax.plot(x_px(p, V), y_px(p, means[s2]), "s", ms=9, mfc="none", mec="#d00000", mew=2,
            label="Table S1 / S3 (trial 2) mean, all cells reproduced" if p == "a" else None)
    ax.plot(x_px(p, V), y_px(p, means[s3]), "D", ms=8, mfc="none", mec="#ff7f0e", mew=2,
            label="Table S2 / S4 (trial 3) mean, all cells reproduced" if p == "a" else None)
    if CHECK_TICKS:   # calibration check: a short mark at every labelled tick value
        for tv in range(-5, 6):
            ax.plot([x_px(p, tv)] * 2, [y_px(p, -10.6), y_px(p, -11.2)], "c-", lw=3)
        for tv in (range(-10, 11, 2) if p == "a" else range(-10, 11, 5)):
            ax.plot([x_px(p, -5.3), x_px(p, -5.1)], [y_px(p, tv)] * 2, "c-", lw=3)
ax.legend(loc="upper left", bbox_to_anchor=(0.09, 0.86), fontsize=10, framealpha=0.95)
ax.set_title(f"Fig. 7: Table 3/4 means lie on 'Forward behaviour' at {t_ok} of {t_n} voltages; Table S1-S4 means lie on "
             f"their paired trial curve at {s_ok} of {s_n} (±{TOL_MM} mm; largest gap {s_max:.2f} mm)", fontsize=11)
fig.text(0.5, 0.008, "Bottom: means of the 10 experiments per voltage, recomputed from the tables, drawn at the figure's own "
         "axis calibration (grid lines -5/5 V and 10/-10 mm of each panel).", ha="center", fontsize=10)
fig.tight_layout(rect=(0, 0.02, 1, 1))
(HERE / "overlays").mkdir(exist_ok=True)
fig.savefig(HERE / "overlays" / "figure_7_overlay.png", dpi=100)
print(f"Tables 3/4 means on 'Forward behaviour': {t_ok} of {t_n} (±{TOL_MM} mm)")
print(f"Tables S1-S4 means on their paired curve: {s_ok} of {s_n}; on any coloured curve: {any_ok} of {len(s_rows)}; "
      f"largest gap to the paired curve {s_max:.2f} mm")
print("wrote figure_comparison.csv and overlays/figure_7_overlay.png")
