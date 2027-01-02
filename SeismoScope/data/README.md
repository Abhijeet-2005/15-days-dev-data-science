# SeismoScope · source notes

### USGS Earthquake Catalog

[Source](https://earthquake.usgs.gov/earthquakes/search/) · [Download request](https://earthquake.usgs.gov/fdsnws/event/1/query?format=csv&starttime=2023-01-01&endtime=2023-12-31T23:59:59.999&minmagnitude=4.5&eventtype=earthquake)

| Snapshot property | Value |
|---|---|
| Retrieved (UTC) | 2026-12-29 |
| Coverage | 1 January to 31 December 2023 UTC |
| Shape | 7,643 records × 22 columns |
| Raw file | `earthquakes.csv` · 1,439,483 bytes |
| Format | FDSN CSV |
| SHA-256 | `52968785b05d5d4e4c53c155facd82bda0dac181f134c2ac67caffc61e1a2ad7` |

Global USGS FDSN CSV, earthquakes only, UTC calendar year 2023, magnitude ≥ 4.5. All matching events returned by the query.

[USGS copyright guidance](https://www.usgs.gov/information-policies-and-instructions/copyrights-and-credits). US federal works generally fall in the public domain in the US. Retain credits for contributing networks.

Depth is measured in kilometres. Magnitude is a logarithmic measure with scale in magType. The error columns remain available for interpretation.

### Data dictionary

| Field | Type | Meaning | Unit | Example | If missing |
| --- | --- | --- | --- | --- | --- |
| time | date/time | Origin instant | UTC | 2023-12-31T19:19:14.340Z | Unknown, excluded from calculation |
| latitude | number | Epicenter latitude | degrees | 12.2725 | Unknown, excluded from calculation |
| longitude | number | Epicenter longitude | degrees | 143.3492 | Unknown, excluded from calculation |
| depth | number | Hypocentral depth | km | 30.121 | Unknown, excluded from calculation |
| mag | number | Reported magnitude | magnitude scale | 4.6 | Unknown, excluded from calculation |
| magType | text | Magnitude type | — | mb | Unreported or inapplicable |
| nst | integer | Stations locating event | count | 24 | Unknown, excluded from calculation |
| gap | number | Largest azimuthal gap | degrees | 60 | Unknown, excluded from calculation |
| dmin | number | Nearest station angular distance | degrees | 1.977 | Unknown, excluded from calculation |
| rms | number | Travel time residual RMS | s | 1.11 | Unknown, excluded from calculation |
| net | text | Network code | — | us | Unreported or inapplicable |
| id | text | Event identifier | — | us6000m2x2 | Unreported or inapplicable |
| updated | date/time | Last revision | UTC | 2024-03-02T21:39:37.040Z | Unknown, excluded from calculation |
| place | text | Location description | — | 180 km SW of Merizo Village, Guam | Unreported or inapplicable |
| type | text | Event category | — | earthquake | Unreported or inapplicable |
| horizontalError | number | Horizontal uncertainty | km | 8.98 | Unknown, excluded from calculation |
| depthError | number | Depth uncertainty | km | 5.924 | Unknown, excluded from calculation |
| magError | number | Magnitude uncertainty | magnitude scale | 0.141 | Unknown, excluded from calculation |
| magNst | integer | Stations for magnitude | count | 15 | Unknown, excluded from calculation |
| status | text | Review status | — | reviewed | Unreported or inapplicable |
| locationSource | text | Location network | — | us | Unreported or inapplicable |
| magSource | text | Magnitude network | — | us | Unreported or inapplicable |

Examples come from the distributed snapshot. Text identifiers retain leading zeros. Empty strings and explicit markers such as `?`, `None` and `null` are treated as missing on a copy. Unknown measurements never imply zero. The dictionary describes analytical types. Raw storage uses strings.

### Interpretation boundaries

Monitoring density varies by region. Magnitude types differ and uncertainties vary. Historical counts provide neither forecasts nor alerts. Negative depths can reflect reference levels. Avoid personal inference from individual records. Source revisions can change a repeat download.

## Reproduction

From `SeismoScope/` run `python download_data.py`. With existing data the script checks schema and the saved digest. To repeat the acquisition use an isolated copy without `data/raw/earthquakes.csv`. The script downloads to a temporary directory and creates a new file exclusively after successful parsing. It leaves the distributed original untouched. Compare the new `metadata/snapshot.json` with the original for query, UTC retrieval date, shape, bytes and checksum. The dictionary in `metadata/fields.csv` documents the release snapshot. Derived exports belong in `processed/`.

Convert ISO timestamps to UTC. The unrestricted view retains missing magnitudes, while a numeric interval requires a known value. Means and medians skip unknown values. The monthly chart groups UTC calendar labels with reports. Each map page holds at most 500 events with valid coordinates, newest first.
