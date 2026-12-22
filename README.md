# Reproducing data in "Polyvinylidene fluoride/sulfonated graphene oxide blend membrane coated with polypyrrole/platinum electrode for ionic polymer metal composite actuator applications" with a random number generator

**Summary**

- All **440 cells** of Supplementary Tables S1–S4 (tip displacement in mm of the two actuators for "trial 2" and "trial 3", rows d1–d10 × 0–5.0 V) are reproduced to the printed 4 decimals.
- The recipe: each cell is the **same cell of the paper's Table 3 or Table 4** ("trial 1") plus a multiple of one uniform draw from MATLAB's default random stream (Mersenne Twister, seed 5489). The draws are taken column by column, 110 per table, and one routine run repeatedly from the start of the stream also produces each table's three multipliers.
- The paper presents the tables as measurements: "This successive deflection experiment was repeated for 3 × 10 (30) times", and "the deflection data for the remaining trials are provided in Table S1–S4" (Results and Discussion). It does not say that any values were simulated.
- Every supplementary cell is at least its trial-1 cell (440 of 440). Tables 3 and 4 print 0 in every row at 0 V; the supplementary trials print 0.0231–0.6736 mm there.
- Figure 7, which the text says plots the trial averages, shows the means of Tables 3 and 4 as "Forward behaviour" (20 of 20 readable voltages within ±0.15 mm), but its "Trial 1" and "Trial 2" curves do not follow the means of Tables S1–S4 (0 of 39 readable points within ±0.15 mm, up to 1.92 mm away).

## Paper

Inamuddin, Heba Abbas Kashmery. "Polyvinylidene fluoride/sulfonated graphene oxide blend membrane coated with polypyrrole/platinum electrode for ionic polymer metal composite actuator applications." *Scientific Reports* 9, 9877 (2019). [doi:10.1038/s41598-019-46305-6](https://doi.org/10.1038/s41598-019-46305-6) · [Europe PMC](https://europepmc.org/article/PMC/PMC6614476)

## Important

Findings discussed in this README file are presented for informational purposes only. Nothing shown or expressed is intended to be an accusation of misconduct against any party, nor should be used in place of an independent investigation by responsible authorities. We believe the material included here is accurate; however, this material has not been independently verified, audited, or tested. We cannot and do not guarantee that it is error-free. Everything here is based on publicly available information, which may be incomplete or in error. Additional information, such as raw data or clarification by the authors, could affect the information presented and any concerns expressed. So far as we know, none of the authors involved in the production of this material have any financial conflicts of interest with the research or researchers discussed.

## How to reproduce

1. **Find the published values.** Open the paper's Supplementary Information, `41598_2019_46305_MOESM1_ESM.docx` (on the article page [doi:10.1038/s41598-019-46305-6](https://doi.org/10.1038/s41598-019-46305-6), under "Supplementary information", or [direct link](https://static-content.springer.com/esm/art%3A10.1038%2Fs41598-019-46305-6/MediaObjects/41598_2019_46305_MOESM1_ESM.docx)). It holds four Word tables, Table S1 to Table S4: rows d1–d10, columns 0 V to 5.0 V, all 110 cells of each. The recipe also uses the article's own Tables 3 and 4 (Results and Discussion). `supplementary_tables_s1_s4.csv` in this repository is a transcription of the four supplementary tables and `tables_3_4.csv` of Tables 3 and 4, so you can check them against the originals.
2. **Get the code.**
   ```
   git clone https://github.com/Metascience-Observatory-Reproductions/Scientific-Reports-2019-PMC6614476-10.1038--s41598-019-46305-6-actuator-tip-displacement.git
   cd Scientific-Reports-2019-PMC6614476-10.1038--s41598-019-46305-6-actuator-tip-displacement
   ```
3. **Install.** Python 3, then
   ```
   pip install -r requirements.txt
   ```
   The replay uses NumPy's legacy `RandomState`, whose stream has not changed between NumPy versions; `RandomState(5489).random_sample()` gives the same numbers as `rand` in a fresh MATLAB session. `replay.m` runs in MATLAB or GNU Octave.
4. **Run the replay.**
   ```
   python replay.py
   ```
   It prints:
   ```
   Table S1 (run 14, base Table 4): draws 2265-2374, multipliers 0.712099 / 4.001426 / 0.194603: 110 of 110 cells reproduced
   Table S2 (run 15, base Table 4): draws 2389-2498, multipliers 0.734304 / 4.055662 / 0.138975: 110 of 110 cells reproduced
   Table S3 (run 20, base Table 3): draws 3095-3204, multipliers 0.707385 / 4.057935 / 0.172331: 110 of 110 cells reproduced
   Table S4 (run 21, base Table 3): draws 3219-3328, multipliers 0.740695 / 4.003398 / 0.104660: 110 of 110 cells reproduced
   largest |published - generated|: 4.9960e-05 (half a printed step is 5e-05)
   440 of 440 published cells reproduced to the printed 4 decimals.
   ```
   Success is the last line `440 of 440 ...` and exit status 0. It writes `compare.csv` with the published value, the generated value and their difference for every cell.
5. **Check it by hand, without this repository's code.** Paste into a plain Python session:
   ```python
   import numpy as np
   u = np.random.RandomState(5489).random_sample(3329)           # = MATLAB rng('default'); rand
   c_low, c_mid, c_high = 0.8 * u[2258], 4.1 * u[2261], 0.2 * u[2264]   # Table S1 multipliers
   print(round(0.00 + c_low * u[2265], 4))          # Table S1, d1, 0 V
   print(round(0.08 + c_low * u[2275], 4))          # Table S1, d1, 0.5 V
   print(round(0.91 + c_mid * u[2285], 4))          # Table S1, d1, 1.0 V
   print(round(9.54 + c_high * u[2355], 4))         # Table S1, d1, 4.5 V
   print(round(13.99 + 0.2 * u[3218] * u[3328], 4))  # Table S4, d10, 5.0 V
   ```
   It prints `0.2599`, `0.5772`, `1.1012`, `9.5979`, `13.998`. The constants 0.00, 0.08, 0.91 and 9.54 are the Table 4 cells of row d1, and 13.99 is the Table 3 cell of row d10 at 5.0 V.

   | printed | published cell |
   |---|---|
   | 0.2599 | Table S1, d1, 0 V |
   | 0.5772 | Table S1, d1, 0.5 V |
   | 1.1012 | Table S1, d1, 1.0 V |
   | 9.5979 | Table S1, d1, 4.5 V |
   | 13.998 | Table S4, d10, 5.0 V |
6. **The other language.**
   ```
   octave --no-gui replay.m
   ```
   Its last line is `440 of 440 published cells reproduced in MATLAB/Octave.`

## Tables

- **Table 3** (Results and Discussion), "Experimental tip displacement data of PVDF/SGO/PPy/Pt ionic polymer metal composite membrane actuator.", and **Table 4**, "Experimental tip displacement data of PVDF/SGO/Pt ionic polymer metal composite membrane actuator.": rows d1–d10, deflection in mm at 0–5.0 V, two decimals, 0 in every row at 0 V.
- **Supplementary Tables S1–S4**: "Table S1. Experimental tip displacement data of PVDF/SGO/Pt IPMC actuator for trial 2." (S2: PVDF/SGO/Pt, trial 3; S3: PVDF/SGO/PPy/Pt, trial 2; S4: PVDF/SGO/PPy/Pt, trial 3). The same layout, four decimals.
- What the paper says the values are (Results and Discussion): "This successive deflection experiment was repeated for 3 × 10 (30) times at the same applied potential of 0–5 V DC for both the IPMCs to attain the performance after multiple repeats. The experimental deflection data (for 10 repeats) of both the IPMC membranes are given in Tables 3 and 4, respectively, while the deflection data for the remaining trials are provided in Table S1–S4. To analyze the deflection hysteresis behaviours the average value of each 10 experiments were taken as one trial at multiple repeats and plotted as shown in Fig. 7(a,b)."
- How the deflections were measured (Experimental, Materials and measurements): "A laser displacement sensor (Model: OADM 20S4460/S14F; Baumer Electronic, Germany) was used to measure the successive steps of bending response and deflection hysteresis behaviour at 0–4 V DC (Direct current)."
- The article has no data availability statement. Its text has no mention of simulation, random numbers or a seed.

## Finding

All 440 cells of Tables S1–S4 are reproduced by this MATLAB program (it also runs in GNU Octave, where `rng('default')` starts a different stream; `replay.m` loads MATLAB's state instead):

```matlab
rng('default')                       % MATLAB's start-up stream: Mersenne Twister, seed 5489

% Table 4 of the paper (PVDF/SGO/Pt, trial 1): rows d1-d10; columns 0, 0.5, 1.0, 1.5, 2.0, 2.5, 3.0, 3.5, 4.0, 4.5, 5.0 V
T4 = [0 0.08 0.91 1.01 1.85 2.85 4.65 5.56 7.58  9.54 10.00
      0 0.05 0.75 0.99 2.02 2.68 4.35 6.21 7.56  9.65 10.21
      0 0.07 0.84 1.11 1.67 2.84 4.24 5.94 7.65  9.86 11.10
      0 0.04 0.64 1.02 1.67 2.64 3.95 5.46 7.35  9.84 10.54
      0 0.05 0.82 1.00 1.94 2.84 3.87 5.32 7.64  9.64 10.64
      0 0.02 0.52 0.95 1.43 3.01 4.08 6.04 7.98  9.65 10.85
      0 0.03 0.81 1.21 1.74 2.73 4.62 6.21 7.24  9.86 10.90
      0 0.07 0.41 1.05 1.64 2.74 4.61 5.31 7.91  9.75 10.57
      0 0.06 0.67 1.21 1.37 2.64 3.98 5.02 7.61 10.21 11.23
      0 0.05 1.00 1.41 1.87 3.05 4.82 6.05 7.84  9.64 11.14];

% Table 3 of the paper (PVDF/SGO/PPy/Pt, trial 1)
T3 = [0 0.12 1.20 2.51 4.58 7.95  9.98 11.51 12.54 13.51 14.00
      0 0.18 1.02 2.57 4.67 7.84 10.57 10.85 13.12 13.65 14.01
      0 0.15 1.65 2.26 4.87 7.65  9.98 11.32 12.68 13.66 14.10
      0 0.14 1.35 2.74 4.68 8.24 10.24 11.45 12.85 13.41 13.90
      0 0.16 0.98 2.65 5.24 8.34  9.87 11.52 12.56 13.54 13.96
      0 0.17 1.00 1.98 5.26 8.64  9.67 11.34 12.85 13.62 14.00
      0 0.18 1.24 2.21 4.87 8.24  9.64 11.25 12.67 13.33 13.94
      0 0.17 1.02 2.34 4.98 7.68  9.57 12.00 12.57 13.80 13.95
      0 0.14 1.34 2.49 5.35 8.24 10.54 11.86 12.67 13.88 14.01
      0 0.13 1.32 2.68 5.34 7.65  9.34 11.35 12.65 13.75 13.99];

for run = 1:21
  % three multipliers, each drawn until it reaches its lower limit
  c_low = 0;  while c_low < 0.7,  c_low = 0.8 * rand;  end   % for 0 and 0.5 V
  c_mid = 0;  while c_mid < 4.0,  c_mid = 4.1 * rand;  end   % for 1.0 to 4.0 V
  c_high = 0; while c_high < 0.1, c_high = 0.2 * rand; end   % for 4.5 and 5.0 V
  C = [c_low c_low c_mid c_mid c_mid c_mid c_mid c_mid c_mid c_high c_high];

  % 110 draws, filled column by column (0 V column first)
  U = rand(10, 11);

  % trial 1 plus the scaled draws, rounded to 4 decimals
  if run == 14, tableS1 = round((T4 + U .* C) * 1e4) / 1e4; end   % PVDF/SGO/Pt, trial 2
  if run == 15, tableS2 = round((T4 + U .* C) * 1e4) / 1e4; end   % PVDF/SGO/Pt, trial 3
  if run == 20, tableS3 = round((T3 + U .* C) * 1e4) / 1e4; end   % PVDF/SGO/PPy/Pt, trial 2
  if run == 21, tableS4 = round((T3 + U .* C) * 1e4) / 1e4; end   % PVDF/SGO/PPy/Pt, trial 3
end
```

- **Base values.** Every supplementary cell starts from the trial-1 cell in the same row and column (Table 4 for the PVDF/SGO/Pt tables S1 and S2, Table 3 for the PVDF/SGO/PPy/Pt tables S3 and S4), and a non-negative amount is added. So each "trial" is trial 1 shifted upwards, cell by cell, by a uniform amount between 0 and a multiplier.
- **Ranges.** Each table has three multipliers: one for 0 and 0.5 V (0.707–0.741 mm), one for 1.0–4.0 V (4.001–4.058 mm) and one for 4.5 and 5.0 V (0.105–0.195 mm). Each is drawn as 0.8, 4.1 or 0.2 times a uniform draw, repeated until it reaches 0.7, 4.0 or 0.1. The small last multiplier is why the 4.5 V and 5.0 V columns stay in narrow bands.
- **Stream positions.** `rand(10, 11)` fills an 11-column matrix column by column, so the 0 V column takes the first 10 draws of each block, the 0.5 V column the next 10, and so on. The blocks are draws 2265–2374, 2389–2498, 3095–3204 and 3219–3328 of one stream, in table order. Each table's multipliers come from the draws just before its block.
- **Runs not in the paper.** Run 14 is the first that the paper contains. Runs 1–13 and 16–19 stand for the draws between the tables; they are explained under "Technical notes".
- **Rounding.** The sums are rounded to 4 decimals. The supplement usually drops trailing zeros (0.966 for 0.9660).
- The paper does not say that any of these values were simulated.

To run the program and compare it with the paper, see "How to reproduce" above.

## Published vs generated values

Rows d1, d2 and d10 of each supplementary table at 0, 1.0, 4.0 and 5.0 V. "Generated" is the program's output rounded to the printed 4 decimals; `compare.csv` has all 440 cells with the unrounded value and the difference.

<table>
  <thead>
    <tr><th rowspan="2">Table</th><th rowspan="2">Deflection (mm)</th><th colspan="2">0 V</th><th colspan="2">1.0 V</th><th colspan="2">4.0 V</th><th colspan="2">5.0 V</th></tr>
    <tr><th>published</th><th>generated</th><th>published</th><th>generated</th><th>published</th><th>generated</th><th>published</th><th>generated</th></tr>
  </thead>
  <tbody>
    <tr><td>Table S1</td><td>d1</td><td align="right">0.2599</td><td align="right">0.2599</td><td align="right">1.1012</td><td align="right">1.1012</td><td align="right">10.9326</td><td align="right">10.9326</td><td align="right">10.1156</td><td align="right">10.1156</td></tr>
    <tr><td>Table S1</td><td>d2</td><td align="right">0.2201</td><td align="right">0.2201</td><td align="right">0.966</td><td align="right">0.9660</td><td align="right">11.2445</td><td align="right">11.2445</td><td align="right">10.265</td><td align="right">10.2650</td></tr>
    <tr><td>Table S1</td><td>d10</td><td align="right">0.4152</td><td align="right">0.4152</td><td align="right">1.2772</td><td align="right">1.2772</td><td align="right">8.2849</td><td align="right">8.2849</td><td align="right">11.1655</td><td align="right">11.1655</td></tr>
    <tr><td>Table S2</td><td>d1</td><td align="right">0.3021</td><td align="right">0.3021</td><td align="right">3.3695</td><td align="right">3.3695</td><td align="right">10.5865</td><td align="right">10.5865</td><td align="right">10.1274</td><td align="right">10.1274</td></tr>
    <tr><td>Table S2</td><td>d2</td><td align="right">0.0255</td><td align="right">0.0255</td><td align="right">3.8341</td><td align="right">3.8341</td><td align="right">7.8457</td><td align="right">7.8457</td><td align="right">10.3154</td><td align="right">10.3154</td></tr>
    <tr><td>Table S2</td><td>d10</td><td align="right">0.3853</td><td align="right">0.3853</td><td align="right">4.359</td><td align="right">4.3590</td><td align="right">8.4983</td><td align="right">8.4983</td><td align="right">11.1991</td><td align="right">11.1991</td></tr>
    <tr><td>Table S3</td><td>d1</td><td align="right">0.0231</td><td align="right">0.0231</td><td align="right">1.2862</td><td align="right">1.2862</td><td align="right">13.9878</td><td align="right">13.9878</td><td align="right">14.006</td><td align="right">14.0060</td></tr>
    <tr><td>Table S3</td><td>d2</td><td align="right">0.2348</td><td align="right">0.2348</td><td align="right">4.4452</td><td align="right">4.4452</td><td align="right">13.7041</td><td align="right">13.7041</td><td align="right">14.0877</td><td align="right">14.0877</td></tr>
    <tr><td>Table S3</td><td>d10</td><td align="right">0.6476</td><td align="right">0.6476</td><td align="right">3.7273</td><td align="right">3.7273</td><td align="right">16.1841</td><td align="right">16.1841</td><td align="right">14.1321</td><td align="right">14.1321</td></tr>
    <tr><td>Table S4</td><td>d1</td><td align="right">0.3184</td><td align="right">0.3184</td><td align="right">1.9973</td><td align="right">1.9973</td><td align="right">12.9354</td><td align="right">12.9354</td><td align="right">14.0786</td><td align="right">14.0786</td></tr>
    <tr><td>Table S4</td><td>d2</td><td align="right">0.1534</td><td align="right">0.1534</td><td align="right">2.2142</td><td align="right">2.2142</td><td align="right">15.3098</td><td align="right">15.3098</td><td align="right">14.097</td><td align="right">14.0970</td></tr>
    <tr><td>Table S4</td><td>d10</td><td align="right">0.386</td><td align="right">0.3860</td><td align="right">1.3791</td><td align="right">1.3791</td><td align="right">14.9591</td><td align="right">14.9591</td><td align="right">13.998</td><td align="right">13.9980</td></tr>
  </tbody>
</table>

## Figure 7 compared with the supplementary tables

Figure 7 plots, for each actuator, a "Forward behaviour" curve, "Trial 1", "Trial 2" and "Compensated by PID" from −5 to 5 V. The tables cover 0 to 5 V. For each table, the mean of its 10 rows at each voltage was compared with the height of the paired curve, read from the published raster image (`make_overlays.py`; calibration from the figure's own grid lines, 1 pixel = 0.04–0.05 mm). Following the legend order, the supplementary "trial 2" tables are paired with "Trial 1" and the "trial 3" tables with "Trial 2". The 5.0 V points sit on the plot frame and could not be read.

| panel | series (table means, 0-5 V) | paired curve | readable voltages | within ±0.15 mm | table mean − curve (mm) |
|---|---|---|---|---|---|
| a | Table 4 (trial 1) | Forward behaviour | 10 | 10 | -0.02 to +0.03 |
| a | Table S1 (trial 2) | Trial 1 | 10 | 0 | -0.66 to +1.57 |
| a | Table S2 (trial 3) | Trial 2 | 10 | 0 | -1.09 to +0.95 |
| b | Table 3 (trial 1) | Forward behaviour | 10 | 10 | +0.04 to +0.11 |
| b | Table S3 (trial 2) | Trial 1 | 9 | 0 | -0.26 to +1.68 |
| b | Table S4 (trial 3) | Trial 2 | 10 | 0 | -0.62 to +1.92 |

- **Forward behaviour (panels a and b):** the curve follows the means of Table 4 (a) and Table 3 (b) at every readable voltage, within 0.11 mm.
- **Trial 1 and Trial 2 (panels a and b):** the curves do not follow the means of Tables S1–S4. At 1.0–4.0 V the table means lie above the paired curve at 28 of 28 readable points; at 0 and 0.5 V they lie below it at 8 of 8. Only 3 of the 40 table means at readable voltages lie within ±0.15 mm of any coloured curve, all at 4.5 V on "Forward behaviour" (`checks.py`, observation 6). In the figure, the two trial curves run above the forward curve by a nearly constant amount at 0–4.0 V (panel a: 0.78–0.83 mm for Trial 1, 1.38–1.41 mm for Trial 2; panel b: 0.61–0.69 mm and 0.95–1.01 mm), while the table means lie 0.20–1.92 mm from their paired curve.

## Figure overlays

Top: the published figure. Bottom: the same figure with the means recomputed from the tables (open circles: Tables 3 and 4, trial 1; red squares and orange diamonds: Tables S1–S4, whose cells are all reproduced by `replay.py`).

![Fig. 7: published, and with the supplementary table means drawn on top](overlays/figure_7_overlay.png)

Fig. 7 of Inamuddin et al. 2019 (CC BY 4.0), with the supplementary table means drawn on top.

## Supporting observations

`python checks.py` prints these, with the numbers:

1. **Only upward shifts.** 440 of 440 supplementary cells are at least the trial-1 cell of the same row and voltage. The increments are 0.0118–0.6736 mm at 0–0.5 V, 0.0073–4.0292 mm at 1.0–4.0 V and 0.0001–0.1761 mm at 4.5–5.0 V. At 0 V, Tables 3 and 4 print 0 in all 20 rows; Tables S1–S4 print 0.0231–0.6736 mm (40 of 40 cells non-zero).
2. **Round-looking cells.** Three cells that look rounded are ordinary generated cells: Table S2 d7 2.0 V `3.0000` (generated 3.000009), Table S2 d7 2.5 V `3.600` (generated 3.599989) and Table S4 d4 1.5 V `2.9999` (generated 2.999947).
3. **Narrow bands at 4.5–5.0 V.** With an increment of at most 0.195 mm there, the 4.5 V and 5.0 V columns vary little, while the 4.0 V column spans 2.98–3.62 mm per table. In 25 of 40 rows of Tables S1–S4 the 4.5 V deflection is smaller than the 4.0 V deflection of the same row; in Tables 3 and 4 this happens in 0 of 20 rows.
4. **Multipliers by rejection.** Run from draw 0, the routine gives 21 blocks; Tables S1–S4 are runs 14, 15, 20 and 21. Over the 21 runs, 162, 765 and 29 draws are rejected by the three loops; the largest rejected values (0.699142, 3.996687, 0.097983) and the smallest accepted ones (0.704053, 4.001426, 0.104660) bracket the limits 0.7, 4.0 and 0.1.
5. **What the positions pin down.** A rejection loop absorbs a shifted start: starting the routine at any of the positions 0–2199 also gives a block at draw 2265. So the stream confirms the routine between the tables (runs 16–19 fill draws 2499–3094 exactly), but not what drew the first 2,258 draws.
6. **Figure 7.** See the section above.
7. **Force tables.** Table 5 prints "Mean 4.06484 mN" and "Standard deviation 0.525"; the mean of its 5 V column is 4.064844, its SD 0.0834 (n − 1). Table 6 prints 2.6684 and 0.734; the 5 V column gives 2.668442 and 0.2458. The means agree, the SDs do not.
8. **Count of repeats.** "3 × 10 (30) times" matches Table 3 or 4 plus two supplementary tables of 10 rows each per actuator.

## Not explained

- **Tables 3 and 4 themselves** (trial 1, two decimals) are not reproduced by any generator. The screen of the article's tables found no match, and a CPU screen of their 20 non-zero columns (`screen/`: 20 columns of 10 values, 34,246 streams of 1,105 seeds, 0 hits) found none either; columns of 10 two-decimal values carry little evidence either way. They are the base of the recipe, not its output.
- **The first 2,258 draws** (before Table S1's multipliers) and the draws of runs 16–19 are not in any table of the paper. The program writes them as runs of the same routine because that fits exactly, but other code that used the same number of draws would give the same tables (observation 5).
- **Figure 7's trial curves** do not follow the means of the supplementary tables; which numbers they plot is not known. The negative half of Figure 7 (−5 to 0 V) has no table in the paper.
- **Force SDs.** The SDs printed in Tables 5 and 6 (0.525, 0.734) do not equal the SD of the 5 V values; the "Repeatability" figures (98.72%, 90.51%) were not recomputed because their formula is not given.

## Open checks

- Whether the article's Tables 5 and 6 (force) and the other figures relate to the same stream was not tested beyond the article-table screen.
- No thesis, preprint or conference version of this work was searched for.
- Figure 6 (successive deflection) was not compared with the tables.

## Technical notes

- MATLAB's `rand` in a fresh session (`rng('default')`) is the Mersenne Twister MT19937 seeded with 5489, giving 53-bit doubles; NumPy's `RandomState(5489).random_sample()` returns the same doubles. Draw numbers in this README are 0-based.
- Each table uses 110 consecutive draws (the matrix `U`) preceded by its three rejection loops. Between Table S1's block (ending at draw 2374) and Table S2's (starting at 2389) the loops use 14 draws; between Table S3 and Table S4 also 14.
- The screen flagged only the four 0 V columns (40 values, multiplier 0.707–0.741, base 0); the other 400 cells were found by subtracting the trial-1 tables.

## Status

- Found with `rngdetect` version 0.6.1 (PMC Open Access supplementary-spreadsheet screen, 2026-12-21).
- Reviewer verdict: *pending*.
- The authors and the journal have not been contacted.
- This repository documents a reproducible numerical match and does not establish how or why the values entered the paper.

## Related reproductions

- [Scientific-Reports-2018-PMC6028589-10.1038--s41598-018-28399-6-ipmc-tip-displacement](https://github.com/Metascience-Observatory-Reproductions/Scientific-Reports-2018-PMC6028589-10.1038--s41598-018-28399-6-ipmc-tip-displacement): Khan A, Jain RK, Banerjee P, Ghosh B, Inamuddin, Asiri AM. "Development, Characterization and Electromechanical Actuation Behavior of Ionic Polymer Metal Composite Actuator based on Sulfonated Poly(1,4-phenylene ether-ether-sulfone)/Carbon Nanotubes." *Scientific Reports* 8, 9909 (2018). Shared author: Inamuddin (King Abdulaziz University in both papers). Its Supplementary Tables 2–4 (IPMC tip displacement, "trial 2" to "trial 4") follow the same recipe from the same MATLAB default stream: the article's trial-1 table plus a multiple of one draw per cell, drawn column by column, with multipliers near 0.7–0.8, 4.0–4.1 and 0.2 × a draw. This paper's acknowledgements thank CSIR-CMERI, Durgapur, "for carrying out the electromechanical characterization", the institute of that paper's first four authors.

## About this reproduction

> This repository documents one paper. A short script reproduces values that the paper
> presents as data or results exactly from a standard random-number generator with a
> well-known seed. The scripts are self-contained (NumPy, and MATLAB/GNU Octave or R where the
> authors probably used that language), so you do not need to trust any detection tool: run
> them and compare the output with the published values.
>
> The match was replayed independently and reviewed against the paper's text. The scripts and
> this write-up were prepared with AI assistance (Claude Opus 5.5); `replay.py` fails unless every
> cell it reports as reproduced equals the published value, and any published cell that does
> not reproduce is listed under "Not explained".
>
> **Reading it.** A reproduced column shows that the published numbers equal a generator's
> output. It does not show how they got there. There can be innocent explanations, such as a
> placeholder table left in by mistake, a disclosed simulation we missed, or undisclosed
> anonymisation. The sections above state what the paper says about the values and what is
> still unexplained.

<!-- rngdetect-kit:start -->
## Generator details

Every block the `rngdetect` screen matched in this paper, with the call that regenerates it.
`rngdetect_replay_kit/` replays each block in a fresh session and checks it cell by cell against the
published values (`published_values.csv` gives each value's sheet and cell). The kit is
written automatically from the screen's fits and covers only those blocks; the sections above
cover the rest of the reproduction.

| block | where | Python (NumPy) | MATLAB / R | stream positions | values reproduced |
|---|---|---|---|---|---|
| F1B1 | 41598_2019_46305_MOESM1_ESM.docx [table 1] | `np.random.seed(5489)`, then `0 + 0.7121 * np.random.random_sample(2275)` | `rng('default')`, then `0 + 0.7121 * rand(2275, 1)` | 2265–2274 | 10 of 10 |
| F2B1 | 41598_2019_46305_MOESM1_ESM.docx [table 2] | `np.random.seed(5489)`, then `0 + 0.7343 * np.random.random_sample(2399)` | `rng('default')`, then `0 + 0.7343 * rand(2399, 1)` | 2389–2398 | 10 of 10 |
| F3B1 | 41598_2019_46305_MOESM1_ESM.docx [table 3] | `np.random.seed(5489)`, then `0 + 0.7074 * np.random.random_sample(3105)` | `rng('default')`, then `0 + 0.7074 * rand(3105, 1)` | 3095–3104 | 10 of 10 |
| F4B1 | 41598_2019_46305_MOESM1_ESM.docx [table 4] | `np.random.seed(5489)`, then `0 + 0.7407 * np.random.random_sample(3229)` | `rng('default')`, then `0 + 0.7407 * rand(3229, 1)` | 3219–3228 | 10 of 10 |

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
| `README.md` | this write-up |
| `supplementary_tables_s1_s4.csv` | Tables S1–S4 as printed (440 cells) |
| `tables_3_4.csv` | the article's Tables 3 and 4 as printed (trial 1, the base of the recipe) |
| `transcribe_tables.py` | writes the two CSVs from the supplementary Word file and the article XML in `sources/` |
| `replay.py` | regenerates Tables S1–S4 with NumPy and compares every cell; writes `compare.csv` |
| `replay.m`, `mt19937_seed5489_state.txt` | the same in MATLAB / GNU Octave (Octave loads MATLAB's start-up state) |
| `compare.csv` | published, generated (unrounded) and difference for all 440 cells |
| `checks.py` | supporting observations 1–8 |
| `make_overlays.py` | reads Figure 7 from the article PDF, writes `figure_comparison.csv` and the overlay |
| `figure_comparison.csv` | table means and Figure 7 curve heights per panel, series and voltage |
| `overlays/figure_7_overlay.png` | Figure 7 as published, and with the table means drawn on top |
| `screen/` | `rngdetect` screen of Tables 3 and 4 (no match) and its input |
| `requirements.txt` | Python packages |
| `rngdetect_replay_kit/` | the `rngdetect` replay kit: `published_values.csv` (each matched value with its sheet and cell), `replay.py`, `replay.m` (MATLAB/Octave), and the `compare.csv` they write |

## Run

```
pip install -r requirements.txt
python replay.py
python checks.py
octave --no-gui replay.m
python make_overlays.py   # needs sources/10.1038--s41598-019-46305-6.pdf
cd rngdetect_replay_kit && python replay.py && octave --no-gui --quiet replay.m
```

**Funding stated** (Acknowledgements). "This work was supported by the Deanship of Scientific Research (DSR), King Abdulaziz University, Jeddah, under grant No. (D-232-130-1439). The authors, therefore, gratefully acknowledge the DSR technical and financial support."
