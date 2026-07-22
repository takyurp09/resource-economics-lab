# Data sources

## World Bank Open Data

The reproducible panel uses the World Bank API v2 and six indicators:

| Variable | Indicator code | Use |
|---|---|---|
| Forest area (% land) | `AG.LND.FRST.ZS` | Forest-stock context |
| Freshwater withdrawals (% internal resources) | `ER.H2O.FWTL.ZS` | Water stress and allocation |
| Capture fisheries production (metric tons) | `ER.FSH.CAPT.MT` | Fishery scale and trends |
| Total natural-resource rents (% GDP) | `NY.GDP.TOTL.RT.ZS` | Resource dependence |
| Oil rents (% GDP) | `NY.GDP.PETR.RT.ZS` | Exhaustible-resource exposure |
| Adjusted net savings (% GNI) | `NY.ADJ.SVNG.GN.ZS` | Weak-sustainability indicator |

`scripts/fetch_real_data.py` requests 2000–2023 for Bangladesh, Brazil, Canada, Chile, Ghana, Indonesia, Norway, and the United States. Missing observations remain missing; the script does not interpolate them.

Source: [World Bank Indicators API](https://api.worldbank.org/v2/). Consult the World Bank indicator pages and data terms before redistribution.

## Interpretation boundary

The country panel is descriptive. Cross-country correlations do not identify the causal effect of resource abundance or policy. The capstone requires students to name omitted variables, measurement differences, and plausible research designs before making causal claims.

