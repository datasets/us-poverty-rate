"""Build the US official poverty rate since 1959 by race and Hispanic origin, from the US Census Bureau's historical
poverty tables (Current Population Survey, Annual Social and Economic Supplement), table 2 (hstpov2.xlsx).

The sheet stacks one block per race or Hispanic-origin group, each with years newest first. Year labels carry
footnote numbers, e.g. "2024 (2)". In years where the survey method changed, Census prints two rows for the same
year (2013 and 2017): the first is comparable with later years (version 1), the second with earlier years (version 2).
Numbers are thousands of people. Writes data/us-poverty-rate.csv. Needs openpyxl. Run: python3 scripts/build.py
"""
import csv
import io
import re
import urllib.request
from pathlib import Path

import openpyxl

ROOT = Path(__file__).resolve().parent.parent
URL = "https://www2.census.gov/programs-surveys/cps/tables/time-series/historical-poverty-people/hstpov2.xlsx"
UA = "datahub-commons-refresh/1.0 (+https://github.com/datasets; hello@datahub.io)"
FIELDS = ["people", "people_in_poverty", "poverty_rate",
          "family_people", "family_people_in_poverty", "family_poverty_rate",
          "female_householder_people", "female_householder_people_in_poverty", "female_householder_poverty_rate",
          "unrelated_people", "unrelated_people_in_poverty", "unrelated_poverty_rate"]
YEAR = re.compile(r"^(\d{4})(?: \((\d+)\))?$")


def cell(v):
    if v is None:
        return ""
    if isinstance(v, (int, float)):
        return f"{v:g}"
    v = str(v).strip()
    assert v in ("", "N", "-", "(X)"), v  # markers for estimates Census does not show
    return ""


def main():
    req = urllib.request.Request(URL, headers={"User-Agent": UA})
    wb = openpyxl.load_workbook(io.BytesIO(urllib.request.urlopen(req, timeout=120).read()), read_only=True, data_only=True)
    rows = list(wb["pov02"].iter_rows(values_only=True))
    out, group, seen = [], None, set()
    for i, r in enumerate(rows):
        first = r[0]
        if first is None:
            continue
        label = str(first).strip()
        m = YEAR.match(label) if isinstance(first, str) else (YEAR.match(str(int(first))) if isinstance(first, (int, float)) else None)
        if m and group:
            year, note = int(m.group(1)), m.group(2) or ""
            version = 2 if (group, year) in seen else 1
            seen.add((group, year))
            values = [cell(v) for v in r[1:13]]
            out.append([group, year, version, note, *values])
        elif i + 1 < len(rows) and rows[i + 1][0] == "Year":
            group = label
        elif label.startswith(("Note:", "Source:", "Footnotes")):
            group = None
    groups = list(dict.fromkeys(o[0] for o in out))
    assert groups[0] == "All Races" and "Hispanic (any race)" in groups, groups
    allr = [o for o in out if o[0] == "All Races" and o[2] == 1]
    assert min(o[1] for o in allr) == 1959 and len({o[1] for o in allr}) == len(allr), len(allr)
    out.sort(key=lambda o: (groups.index(o[0]), o[1], o[2]))
    with open(ROOT / "data" / "us-poverty-rate.csv", "w", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["group", "year", "version", "footnote", *FIELDS])
        w.writerows(out)
    print(f"{len(out)} rows, {len(groups)} groups")


if __name__ == "__main__":
    main()
