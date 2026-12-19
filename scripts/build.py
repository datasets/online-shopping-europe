"""Build data/online-shopping-europe.csv from Eurostat isoc_ec_ibuy (2002-2019) and isoc_ec_ib20 (2020-) in archive/.
    python3 scripts/build.py   (standard library only)

One row per country (and the EU) and year: the share of people aged 16 to 74 who bought something online in the
three months before the survey. Old EU aggregates (EU15, EU28 and so on) and the euro area are left out. Stops if a
column is missing, a key repeats, the two tables overlap, or an unknown area code appears.
"""
import csv, pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
NAMES = {"EU27_2020": "European Union (27)", "AL": "Albania", "AT": "Austria", "BA": "Bosnia and Herzegovina",
         "BE": "Belgium", "BG": "Bulgaria", "CH": "Switzerland", "CY": "Cyprus", "CZ": "Czechia", "DE": "Germany",
         "DK": "Denmark", "EE": "Estonia", "EL": "Greece", "ES": "Spain", "FI": "Finland", "FR": "France",
         "HR": "Croatia", "HU": "Hungary", "IE": "Ireland", "IS": "Iceland", "IT": "Italy", "LT": "Lithuania",
         "LU": "Luxembourg", "LV": "Latvia", "ME": "Montenegro", "MK": "North Macedonia", "MT": "Malta",
         "NL": "Netherlands", "NO": "Norway", "PL": "Poland", "PT": "Portugal", "RO": "Romania", "RS": "Serbia",
         "SE": "Sweden", "SI": "Slovenia", "SK": "Slovakia", "TR": "Türkiye", "UK": "United Kingdom", "XK": "Kosovo"}
SKIP = {"EA", "EU15", "EU25", "EU27_2007", "EU28"}
FLAGS = {"": "", "b": "break in series", "e": "estimated", "u": "low reliability", "p": "provisional"}


def fail(msg):
    raise SystemExit(f"build: {msg}")


out = {}
for fn, series in (("ibuy-2002-2019.csv", "2002-2019 table"), ("ib20.csv", "2020 onwards table")):
    with open(ROOT / "archive" / fn, newline="", encoding="utf-8-sig") as f:
        rd = csv.DictReader(f)
        if not {"geo", "TIME_PERIOD", "OBS_VALUE", "OBS_FLAG", "indic_is", "ind_type", "unit"} <= set(rd.fieldnames):
            fail(f"{fn}: columns changed: {rd.fieldnames}")
        for r in rd:
            if (r["indic_is"], r["ind_type"], r["unit"]) != ("I_BUY3", "IND_TOTAL", "PC_IND"):
                fail(f"{fn}: unexpected series {r['indic_is']} {r['ind_type']} {r['unit']}")
            if r["geo"] in SKIP:
                continue
            if r["geo"] not in NAMES:
                fail(f"{fn}: unknown area {r['geo']}")
            if r["OBS_FLAG"] not in FLAGS:
                fail(f"{fn}: unknown flag {r['OBS_FLAG']!r}")
            if r["OBS_VALUE"] == "":
                continue
            k = (r["geo"], int(r["TIME_PERIOD"]))
            if k in out:
                fail(f"duplicate {k}")
            out[k] = {"year": k[1], "geo": r["geo"], "country": NAMES[r["geo"]], "share_pct": float(r["OBS_VALUE"]),
                      "flag": FLAGS[r["OBS_FLAG"]], "table": series}
rows = sorted(out.values(), key=lambda r: (r["geo"] != "EU27_2020", r["country"], r["year"]))
with open(ROOT / "data" / "online-shopping-europe.csv", "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=list(rows[0]), lineterminator="\n")
    w.writeheader()
    w.writerows(rows)
print(f"data/online-shopping-europe.csv: {len(rows)} rows, {len({r['geo'] for r in rows})} areas, "
      f"{min(r['year'] for r in rows)} to {max(r['year'] for r in rows)}")
