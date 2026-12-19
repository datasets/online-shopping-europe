# Fact sheet (for the fact check; excluded from DataHub sync)

```sh
python3 - <<'PY'
import csv
r=list(csv.DictReader(open('data/online-shopping-europe.csv'))); g=lambda c,y: next((x['share_pct'] for x in r if x['geo']==c and x['year']==str(y)),None)
for c,ys in [('EU27_2020',(2007,2019,2026)),('RO',(2008,2026)),('BG',(2008,2026)),('IT',(2008,2026)),('TR',(2008,2026)),('IE',(2026,)),('NL',(2026,)),('NO',(2026,)),('DK',(2026,)),('DE',(2020,2021,2026))]:
    print(c,[(y,g(c,y)) for y in ys])
PY
```

Expected: EU 19.85 (2007), 48.97 (2019), 65.38 (2026); Romania 2.51 -> 48.08; Bulgaria 1.67 -> 43.66 (lowest EU country 2026); Italy 6.54 -> 49.82; Türkiye 2.59 -> 48.28; Ireland 88.07, Netherlands 87.58, Norway 86.41, Denmark 85.36; Germany 75.03 (2020), 69.0 (2021, break), 72.63 (2026). UK last year 2020.
