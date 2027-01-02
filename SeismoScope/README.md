![Earth with illuminated fault patterns — illustrative artwork](assets/images/banner.webp)

# SeismoScope · Global Earthquake Pattern Analysis

**Explore the changing patterns beneath our planet.**

Data Science · JIT ACM Student Chapter · 15 Days Dev Challenge 2026 · 25 December 2026 – 8 January 2027

[Overview](#overview) · [Workspace](#workspace) · [Setup](#setup) · [Dataset](#dataset) · [Methods](#methods) · [Architecture](#architecture) · [Notebook](#notebook) · [Testing](#testing) · [Troubleshooting](#troubleshooting) · [Contributing](#contributing) · [References](#references)

## Overview

A global catalogue groups events from different instruments and networks. Students of geoscience can compare depth and magnitude while retaining the reporting network, magnitude scale and uncertainty behind each record.

The objective is to trace each chart back to recorded observations. Use the dashboard to compare selections, the terminal to check an unfiltered result and the notebook to follow the calculations in Pandas.

## Workspace

- **Overview** — Read event count and magnitude statistics alongside median depth in km.
- **Earthquake Explorer** — Choose an event ID to inspect place, clock, magnitude type and errors. Adjust both date and magnitude bounds.
- **Global Map** — Read positions and popups in map pages. Cyan is below 5, yellow is 5 to below 6, orange starts at 6 and gray means unknown.
- **Magnitude Analysis** — Inspect histograms and the scatter of magnitude on x against depth in km on y. The table gives valid counts and quartiles.
- **Historical Trends** — Compare monthly counts with monthly mean magnitude. Boundary months may be incomplete.
- **Data Sources** — Review provenance, selection, credits and the complete field dictionary.

### Example session

1. Start with **Overview** and note the selected period and counts.
2. Set the sidebar selection to **Magnitude 5–6**. Only events inside the inclusive interval remain.
3. Restore the full range and clear category or search controls. Open **Global Map**. Advance one page on the full snapshot. The next group of earthquake IDs appears.
4. Use the table toolbar for local search. Table search affects only the visible grid. Sidebar filters apply to the analysis. Source notes describe the complete snapshot.

### Design and access

The interface pairs a `#101B2D` sidebar with a `#0B1220` canvas. Primary `#F97316` and secondary `#22D3EE` accents distinguish controls and data. Monospace headings and high-contrast labels separate events from scientific units. Numeric tables and text labels supplement colors. Use the sidebar toggle at narrow widths and scroll wide tables horizontally. All artwork is conceptual and AI-generated, including the banner. Only data-derived figures represent observations.

## Setup

Use Python 3.11, pip, a modern browser and Git for repository work. A laptop with 4–8 GB RAM should accommodate one dashboard. Allow roughly 2–3 GB of disk for packages, data and temporary files. Dependencies and fresh acquisitions need internet. The bundled snapshot supports local analysis. Map scripts and tiles require connectivity. The coordinate table remains usable offline.

Fork [the JIT ACM repository](https://github.com/jitacm/15-days-dev-data-science), then replace YOUR-USERNAME with your GitHub handle.

```sh
git clone https://github.com/YOUR-USERNAME/15-days-dev-data-science.git
cd 15-days-dev-data-science
cd SeismoScope
python -m venv .venv
```

For a ZIP checkout, start in the extracted `SeismoScope` folder and run just the environment creation command. Activate in the same terminal using the matching command.

| Shell | Activation |
|---|---|
| Windows PowerShell | `.venv\Scripts\Activate.ps1` |
| Windows Command Prompt | `.venv\Scripts\activate.bat` |
| Linux or macOS | `source .venv/bin/activate` |

```sh
python -m pip install -r requirements.txt
python download_data.py
python -m streamlit run app.py
```

Stop the server with Ctrl+C. Run the terminal summary and tests separately.

```sh
python main.py
python -m pytest
```

## Dataset

See [data notes](data/README.md) for acquisition and verification.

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

## Methods

Convert ISO timestamps to UTC. The unrestricted view retains missing magnitudes, while a numeric interval requires a known value. Means and medians skip unknown values. The monthly chart groups UTC calendar labels with reports. Each map page holds at most 500 events with valid coordinates, newest first.

**Calculation.** Median depth is the middle ordered depth, or the mean of two central depths. For 5 and 9 km it is 7 km. An arithmetic mean of logarithmic magnitudes does not measure released energy.

A DataFrame holds one source record per row. Grouping combines rows with a common label. Counts measure frequency, while the arithmetic mean divides the observed sum by its valid count. Empty groups and missing measurements have distinct meanings. Exact duplicates remain in the raw file. Use the event ID to check reported errors and magnitude type.

## Architecture

```mermaid
flowchart TD
  A["Official source"] --> B["Download and validate"]
  B --> C["Local snapshot"]
  C --> D["Load source strings"]
  D --> E["Parse a copy"]
  E --> F["Selected observations"]
  F --> G["Magnitude Analysis"]
  G --> H["Charts and tables"]
  E --> I["Notebook and CLI"]
```

The app caches the loaded frames by raw file modification time. It applies the sidebar selection before page calculations. The CLI uses the complete snapshot.

### Dependencies

| Library | Role | Version constraint |
|---|---|---|
| pandas | Table operations and parsing | `pandas>=2.2,<3` |
| numpy | Finite numeric values and arrays | `numpy>=1.26,<2.4` |
| matplotlib | Notebook figures | `matplotlib>=3.8,<3.11` |
| seaborn | Statistical notebook graphics | `seaborn>=0.13,<0.14` |
| streamlit | Dashboard and filters | `streamlit>=1.50,<2` |
| plotly | Interactive figures | `plotly>=6,<7` |
| requests | Streaming acquisition | `requests>=2.32,<3` |
| Pillow | Image support | `Pillow>=10,<13` |
| pytest | Regression tests | `pytest>=8,<10` |
| notebook | Interactive notebook environment | `notebook>=7,<8` |
| folium | Location maps | `folium>=0.19,<1` |
| streamlit-folium | Map embedding | `streamlit-folium>=0.25,<0.30` |

### Folder contents

Paths are relative to `SeismoScope/`.

| File | Purpose |
|---|---|
| `.gitattributes` | Preserve source file line endings |
| `.gitignore` | Local exclusions |
| `.streamlit/config.toml` | Streamlit theme |
| `CONTRIBUTING.md` | Development and review process |
| `README.md` | Documentation |
| `app.py` | Streamlit navigation, selection and displays |
| `assets/favicon.png` | Browser tab icon |
| `assets/icons/source.svg` | Source panel icon |
| `assets/images/banner.webp` | README and notebook artwork |
| `assets/images/context.webp` | Dataset illustration |
| `assets/images/hero.webp` | Dashboard artwork |
| `assets/logo.svg` | Project mark |
| `assets/style.css` | Responsive dashboard styling |
| `data/README.md` | Documentation |
| `data/metadata/fields.csv` | Source dictionary |
| `data/metadata/snapshot.json` | Retrieval provenance and digest |
| `data/processed/.gitkeep` | Empty output directory marker |
| `data/raw/earthquakes.csv` | Original observations for analysis |
| `download_data.py` | Snapshot acquisition and integrity checks |
| `main.py` | Terminal summary |
| `notebooks/SeismoScope.ipynb` | Executable analysis |
| `reports/figures/.gitkeep` | Empty output directory marker |
| `requirements.txt` | Package versions |
| `src/__init__.py` | Python package marker |
| `src/charts.py` | Chart construction and labels |
| `src/data_loader.py` | Raw validation and loading |
| `src/earthquake_map.py` | Epicentre markers |
| `src/magnitude_analysis.py` | Magnitude bounds and depth statistics |
| `src/preprocessing.py` | Typed copy and calendar selection |
| `src/temporal_analysis.py` | Monthly grouping |
| `tests/test_data_loader.py` | Offline regression tests |
| `tests/test_earthquake_analysis.py` | Offline regression tests |

## Notebook

From the activated environment run

```sh
python -m jupyter notebook
```

Open [the analysis notebook](notebooks/SeismoScope.ipynb) with the Python 3.11 environment. Restart the kernel and run all cells in order. The audit examines storage types, gaps and duplicates before the typed summary and historical trends figures. Compare the displayed group totals with the eligible observations. The notebook reads the full file independently of the browser session.

## Testing

Run `python -m pytest` in this folder. Tests use the local snapshot and isolated fixtures. Use a disposable copy for file error checks.

| ID | Test | Input | Expected result |
|---|---|---|---|
| T01 | Local reuse | Run download_data.py twice | Digest stays unchanged |
| T02 | Console | Run main.py | 7,643 rows on bundled data |
| T03 | Navigation | Open Overview | Summary and attribution appear |
| T04 | Filter | Magnitude 5–6 | Only events inside the inclusive interval remain |
| T05 | Period | Restrict the range to the first available date or year | Only that period remains after clearing category filters |
| T06 | Restore | Reload in a fresh tab | Full selection is available |
| T07 | Schema | Open Data Sources | 22 field definitions |
| T08 | Inspection | Open Earthquake Explorer | Table shows selected records and field counts |
| T09 | Missingness | Compare a blank count to the selected row count | Percentage equals count divided by rows times 100 |
| T10 | Global Map | Advance one page on the full snapshot | The next group of earthquake IDs appears |
| T11 | Chart | Hover a bar or point | Tooltip identifies its plotted value |
| T12 | Small screen | Narrow browser and reopen sidebar | Controls remain reachable |
| T13 | Absent file | Start the app in a disposable copy without raw data | Recovery message identifies the data path |
| T14 | Invalid file | Use a header-only file in a separate copy | Loader rejects the empty dataset |

## Troubleshooting

- **Interpreter** — check `python --version`. On Windows use `py -3.11 -m venv .venv` if multiple interpreters are installed.
- **Activation** — if PowerShell blocks scripts, open Command Prompt and use the batch activation command. On Unix use `python3.11` to create the environment.
- **Imports** — verify `python -m pip --version` points inside the environment, then reinstall from this folder's requirements.
- **Data** — run from `SeismoScope/`. Restore absent metadata from the distribution. For an absent raw file run `python download_data.py`. If offline, use the packaged copy.
- **Download errors** — check the source link, connection and free space. Retry in a clean copy. A digest mismatch warrants preserving the local file and comparing it with the original.
- **Parsing** — use the documented delimiter and UTF-8. Re-extract a clean copy if spreadsheet software changed quoting, identifiers or dates.
- **Memory** — close other kernels and run one dashboard at a time. Avoid opening large exports in spreadsheet software.
- **Server** — if the default port is busy, run `python -m streamlit run app.py --server.port 8502`.
- **SeismoScope** — Use the event ID to check reported errors and magnitude type.

## Contributing

Read [CONTRIBUTING.md](CONTRIBUTING.md) for review standards and the pull request template.

Check open and closed issues and pull requests for overlap. From the project directory, create a branch before editing. Use a descriptive branch name such as `fix/short-description` or `docs/short-description`.

```sh
git switch -c fix/short-description
# After editing and testing
git status --short
git add -p .
git diff --cached
git commit -m "fix(SeismoScope): describe the verified change"
git push -u origin HEAD
```

Stage new files explicitly by path. Open a pull request from your fork to the official repository's default branch. Review the Files changed tab and explain the evidence. **The pull request is the submission.**

## References

- [USGS Earthquake Catalog](https://earthquake.usgs.gov/earthquakes/search/)
- [Pandas documentation](https://pandas.pydata.org/docs/) and [Streamlit documentation](https://docs.streamlit.io/)
- [Plotly Python](https://plotly.com/python/) and [Seaborn](https://seaborn.pydata.org/)
- [NIST statistical handbook](https://www.itl.nist.gov/div898/handbook/)

Thanks to the JIT ACM Student Chapter, the data providers and the maintainers of the open-source libraries listed above. Artwork was generated for this project and carries no provider endorsement.
