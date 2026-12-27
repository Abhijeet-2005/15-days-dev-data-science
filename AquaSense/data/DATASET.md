# AquaSense data guide

Original synthetic teaching data for AquaSense. No external collection or source URL applies. The CSV files are released under [CC0 1.0](https://creativecommons.org/publicdomain/zero/1.0/) for copying, adaptation and redistribution. All files use UTF-8, comma separators and a header row.

Use these records to practice comparing district and water source while tracking changes in coverage.

- **water_quality.csv** contains 5,555 records and 15 columns.

## Design and assumptions

The simulation uses Python's seeded random stream with seed **310**. The sampler draws dates across 2021–2025 and sites in 50 districts. Each site represents a source. Hardness varies by source, dissolved solids track hardness and conductivity tracks solids. Rainy months broaden surface turbidity. Temperature follows an annual cycle. Chloramine levels differ for municipal supply. Row order is shuffled. The seed documents the original simulation and the bundled files are the reference snapshot.

## Categories and time

River and Lake denote open surface sites. Reservoir denotes stored surface water. Groundwater represents a bore source, Well a dug source and Municipal supply a distribution point. Concentrations are simulated with no safety threshold. Calendar dates use YYYY-MM-DD with occasional DD/MM/YYYY entries.  A dash in the unit column indicates an identifier, label or calendar value. Examples show populated entries. Pandas may initially represent dates as text and nullable integers as decimals.

## Schema

### water_quality.csv

| Column | Expected type | Meaning | Unit | Example |
|---|---|---|---|---|
| `sample_id` | text | Sample code | — | W00017 |
| `collection_date` | date | Day of collection | — | 2023-09-30 |
| `state` | text | Sampling state | — | Madhya Pradesh |
| `district` | text | Sampling district | — | Indore |
| `sampling_location` | text | Station name | — | Indore station 5 |
| `water_source` | text | Origin of water | — | Well |
| `ph` | decimal | Acidity scale | pH | 7.24 |
| `hardness_mg_l` | decimal | Hardness as CaCO₃ | mg/L | 256.89 |
| `solids_mg_l` | decimal | Dissolved solids | mg/L | 428.54 |
| `chloramines_mg_l` | decimal | Chloramine concentration | mg/L | 0.04 |
| `sulphate_mg_l` | decimal | Sulphate concentration | mg/L | 18.69 |
| `conductivity_us_cm` | decimal | Electrical conductivity | µS/cm | 692.0 |
| `organic_carbon_mg_l` | decimal | Organic carbon concentration | mg/L | 6.76 |
| `turbidity_ntu` | decimal | Water cloudiness | NTU | 6.92 |
| `temperature_celsius` | decimal | Water temperature | °C | 28.47 |

## Blanks and deliberate quality issues

An empty CSV field indicates an unknown or inapplicable value. Preserve the distinction from numeric zero. Mixed collection dates and spelling variants in source and district labels can split groups. Missing pH, sulphate and temperature readings are unknown. Calendar dates use YYYY-MM-DD with occasional DD/MM/YYYY entries. Exact copies were appended to about 1% of the observations. Investigate extreme values before excluding them. Review unfamiliar categories against the vocabulary before treating them as invalid.

## Cleaning and validation

Record group sizes before and after each change. Keep original labels alongside proposed mappings until ambiguous cases have been reviewed. Compare repeated IDs across all fields before deciding what to retain. Confirm each station maps to a consistent district and source. Test pH boundaries and verify concentration units before combining fields.

## Load and preserve

Run `python src/load_data.py` from the project root. For a Python session in that directory use

```python
from src.load_data import load_dataset

df = load_dataset()
```

Leave [raw inputs](raw/) unchanged. Save derived tables under [processed](processed/) and document source columns, exclusions and transformation order.

## Interpretation and privacy

A station can be sampled repeatedly. Distinguish a repeat visit from a repeated sample ID. Results describe simulated measurements and cannot establish drinking water safety. Never join identifiers to personal information. Label published summaries as synthetic and include coverage limits. See the [project guide](../README.md).
