Two in three people in the EU shopped online in the past three months in 2026, up from one in five in 2007; among EU countries Ireland leads at 88% and Bulgaria trails at 44%. Montenegro, outside the EU, is lower still at 33%. The share of people aged 16 to 74 who bought something online in the previous three months, for 38 European countries and the EU, yearly since 2002 (the EU from 2007), from Eurostat's ICT usage survey.

Updated annually (see Upkeep).

## What stands out

- **From one in five to two in three.** 20% of people in the EU had shopped online in the previous three months in 2007, 49% in 2019 and 65% in 2026.
- **The east and south caught up fast.** Romania went from 3% in 2008 to 48% in 2026, Bulgaria from 2% to 44% and Italy from 7% to 50%; Türkiye, outside the EU, from 3% to 48%.
- **The leaders are near saturation.** Ireland (88%), the Netherlands (88%), Norway (86%) and Denmark (85%) led in 2026. Germany, at 75% in 2020, was at 73% in 2026, partly because of a break in its series in 2021.

## Data

### data/online-shopping-europe.csv

One row per area (38 countries plus the EU of 27) and survey year, 2002 to 2026: the percent of people aged 16 to 74 whose last online purchase was in the three months before the survey, with Eurostat's flag and the table it came from. Coverage varies: not every country is in every year, and the EU figure starts in 2007.

## Caveats

- **Two tables.** Eurostat changed the survey's questions in 2020; values from 2020 come from table isoc_ec_ib20 and earlier ones from isoc_ec_ibuy. Treat the 2019-2020 step with care.
- **Breaks and estimates** are flagged (`flag`), for example the breaks in 2021 for the EU, Germany and Ireland.
- **Survey estimates** for people aged 16 to 74, not purchases or spending: someone who bought once counts the same as a daily shopper.
- **United Kingdom** data stop in 2020.

## Source and licence

Source: Eurostat, Internet purchases by individuals, tables isoc_ec_ib20 (2020 onwards, https://ec.europa.eu/eurostat/databrowser/view/isoc_ec_ib20/default/table) and isoc_ec_ibuy (2002-2019, https://ec.europa.eu/eurostat/databrowser/view/isoc_ec_ibuy/default/table); indicator I_BUY3, all individuals, percent.

Licence: Creative Commons Attribution 4.0, under Eurostat's reuse policy (https://ec.europa.eu/eurostat/help/copyright-notice). Please credit Eurostat.

## Upkeep

Updated annually: a GitHub Actions workflow (`.github/workflows/update.yml`) re-fetches both tables each month and commits the rebuilt CSV after the data gate passes when Eurostat adds a year (usually December). To run by hand: `sh scripts/fetch.sh && python3 scripts/build.py` (standard library only).
