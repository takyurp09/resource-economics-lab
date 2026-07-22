"""Fetch compact, public country panels from the World Bank API.

The script is deterministic with respect to the requested indicators and years.
API responses retain source identifiers in the accompanying manifest.
"""

from __future__ import annotations

import hashlib
import json
from pathlib import Path

import pandas as pd
import requests

ROOT = Path(__file__).parents[1]
OUT = ROOT / "data" / "real"
OUT.mkdir(parents=True, exist_ok=True)

INDICATORS = {
    "forest_share": "AG.LND.FRST.ZS",
    "freshwater_withdrawal_share": "ER.H2O.FWTL.ZS",
    "capture_fisheries_tonnes": "ER.FSH.CAPT.MT",
    "natural_resource_rents_gdp": "NY.GDP.TOTL.RT.ZS",
    "oil_rents_gdp": "NY.GDP.PETR.RT.ZS",
    "adjusted_net_savings_gni": "NY.ADJ.SVNG.GN.ZS",
}
COUNTRIES = ["USA", "CAN", "BRA", "NOR", "BGD", "IDN", "GHA", "CHL"]
YEARS = "2000:2023"


def fetch_indicator(label: str, code: str) -> pd.DataFrame:
    url = f"https://api.worldbank.org/v2/country/{';'.join(COUNTRIES)}/indicator/{code}"
    response = requests.get(url, params={"date": YEARS, "format": "json", "per_page": 20000}, timeout=60)
    response.raise_for_status()
    payload = response.json()
    rows = payload[1] or []
    return pd.DataFrame(
        {
            "iso3": [r["countryiso3code"] for r in rows],
            "country": [r["country"]["value"] for r in rows],
            "year": [int(r["date"]) for r in rows],
            label: [r["value"] for r in rows],
        }
    )


def main() -> None:
    panel = None
    for label, code in INDICATORS.items():
        frame = fetch_indicator(label, code)
        keys = ["iso3", "country", "year"]
        panel = frame if panel is None else panel.merge(frame, on=keys, how="outer")
    panel = panel.sort_values(["iso3", "year"])
    output = OUT / "world_bank_resource_panel.csv"
    panel.to_csv(output, index=False)
    digest = hashlib.sha256(output.read_bytes()).hexdigest()
    manifest = {
        "generated_utc": pd.Timestamp.now(tz="UTC").isoformat(),
        "file": output.name,
        "sha256": digest,
        "coverage": {"countries": COUNTRIES, "years": YEARS},
        "source": "World Bank Open Data API v2",
        "source_url": "https://api.worldbank.org/v2/",
        "indicators": INDICATORS,
        "license_note": "World Bank data are used under the World Bank data terms of use.",
    }
    (OUT / "manifest.json").write_text(json.dumps(manifest, indent=2) + "\n")
    print(f"Wrote {len(panel):,} rows to {output.relative_to(ROOT)}")


if __name__ == "__main__":
    main()

