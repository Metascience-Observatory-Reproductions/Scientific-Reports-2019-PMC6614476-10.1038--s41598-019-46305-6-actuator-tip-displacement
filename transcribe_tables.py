"""Transcribe the tip-displacement tables of Inamuddin & Kashmery 2019 into CSV.

Reads (not committed; see README "How to reproduce", step 1, for where to get them):
- sources/41598_2019_46305_MOESM1_ESM.docx  (Supplementary Tables S1-S4)
- sources/10.1038--s41598-019-46305-6.xml   (the article's JATS XML: Tables 3 and 4)

Writes supplementary_tables_s1_s4.csv and tables_3_4.csv with the cells exactly as printed.
Needs only the Python standard library.
"""

import csv
import re
import zipfile
import xml.etree.ElementTree as ET
from pathlib import Path

HERE = Path(__file__).resolve().parent
VOLTS = ["0 V", "0.5 V", "1.0 V", "1.5 V", "2.0 V", "2.5 V", "3.0 V", "3.5 V", "4.0 V", "4.5 V", "5.0 V"]
W = "{http://schemas.openxmlformats.org/wordprocessingml/2006/main}"

# --- Supplementary Tables S1-S4 (Word file) -------------------------------------------
with zipfile.ZipFile(HERE / "sources" / "41598_2019_46305_MOESM1_ESM.docx") as z:
    body = ET.fromstring(z.read("word/document.xml")).find(W + "body")


def text(el):
    return "".join(t.text or "" for t in el.iter(W + "t")).strip()


captions, tables = [], []
for el in body:
    if el.tag == W + "p" and text(el).startswith("Table S"):
        captions.append(re.sub(r"\s+", " ", text(el)))
    elif el.tag == W + "tbl":
        tables.append([[text(tc) for tc in tr.iter(W + "tc")] for tr in el.iter(W + "tr")])
assert len(captions) == len(tables) == 4

with open(HERE / "supplementary_tables_s1_s4.csv", "w", newline="") as f:
    w = csv.writer(f)
    w.writerow(["table", "caption", "Deflection (mm)"] + VOLTS)
    for cap, rows in zip(captions, tables):
        label = cap.split(".")[0]                       # "Table S1"
        for r in rows[2:]:                              # two header rows
            assert len(r) == 12 and r[0].startswith("d")
            w.writerow([label, cap, r[0]] + r[1:])

# --- Tables 3 and 4 of the article (JATS XML) -----------------------------------------
root = ET.parse(HERE / "sources" / "10.1038--s41598-019-46305-6.xml").getroot()
with open(HERE / "tables_3_4.csv", "w", newline="") as f:
    w = csv.writer(f)
    w.writerow(["table", "caption", "Deflection (mm)"] + VOLTS)
    for tw in root.iter("table-wrap"):
        label = "".join(tw.find("label").itertext()).strip()
        if label not in ("Table 3", "Table 4"):
            continue
        cap = re.sub(r"\s+", " ", "".join(tw.find("caption").itertext())).strip()
        for tr in tw.iter("tr"):
            cells = ["".join(c.itertext()).strip() for c in tr if c.tag in ("td", "th")]
            if cells and re.fullmatch(r"d\d+", cells[0]):
                assert len(cells) == 12
                w.writerow([label, cap] + cells)
print("wrote supplementary_tables_s1_s4.csv and tables_3_4.csv")
