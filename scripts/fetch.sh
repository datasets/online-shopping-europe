#!/bin/sh
# Download Eurostat's internet-purchases tables (share of people aged 16-74 who bought online in the last 3 months):
# isoc_ec_ib20 (2020 onwards) and isoc_ec_ibuy (2002-2019, no longer updated), filtered, as SDMX-CSV into archive/.
set -eu
mkdir -p "$(dirname "$0")/../archive"
cd "$(dirname "$0")/../archive"
UA="datahub-commons-refresh/1.0 (+https://github.com/datasets; hello@datahub.io)"
API=https://ec.europa.eu/eurostat/api/dissemination/sdmx/2.1/data
curl -sSf -A "$UA" -o ib20.csv "$API/isoc_ec_ib20/A.IND_TOTAL.I_BUY3.PC_IND.?format=SDMX-CSV"
curl -sSf -A "$UA" -o ibuy-2002-2019.csv "$API/isoc_ec_ibuy/A.I_BUY3.IND_TOTAL.PC_IND.?format=SDMX-CSV"
