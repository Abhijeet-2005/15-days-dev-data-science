# Contributing to AgriVision

A district may report several crops during a season but share the same rainfall measurement across them. This project puts production and weather in separate tables so the unit of observation stays visible. A careful join matters as much as a well-labelled chart.

Contributors are welcome to combine analyses, improve code and documentation, add visualizations and propose new questions. Discuss assumptions in a GitHub issue or pull request so other contributors can reproduce the work.

## Understand the project and dataset

Read the [project guide](README.md) and [data dictionary](data/DATASET.md). The climate grid covers 50 districts across ten Indian states and three seasons in each start year from 1990 through 2024. Regional and seasonal factors shape rainfall and temperature. Three distinct crops are drawn per cell from seasonal lists. Area, crop type, irrigation, year and rainfall influence tonnage. Long crops are assigned to a reporting season.

Three crop rows can refer to the same climate observation. Counting rainfall once per crop can distort regional summaries. Simulated associations cannot establish causality or guide planting decisions.

## Development setup and GitHub workflow

Fork the [domain repository](https://github.com/jitacm/15-days-dev-data-science). Replace YOUR-USERNAME with your GitHub handle. Use a short descriptive branch name with a prefix such as `feature/`, `fix/` or `docs/`.

```sh
git clone https://github.com/YOUR-USERNAME/15-days-dev-data-science.git
cd 15-days-dev-data-science/AgriVision
git switch -c feature/agrivision-dataset-merging
```

From the project directory, create an isolated environment with Python 3.10 or later and pip.

```sh
python -m venv venv
```

Activate in Windows PowerShell with `.\venv\Scripts\Activate.ps1` or in Linux and macOS shells with `source venv/bin/activate`. Install the dependencies in that environment.

```sh
python -m pip install -r requirements.txt
```

## How to run

```sh
python src/load_data.py
jupyter notebook
```

Open [the notebook](notebooks/AgriVision.ipynb), select the environment’s Python kernel and run the cells in order. The data files work offline after installation. If imports fail, check which Python the kernel uses.

## Project structure and changes

Use `src/` for reusable functions and `notebooks/` for investigations. New scripts, separate notebooks and visualization files can reduce merge conflicts. Paths in the table are suggestions and can include new modules. Preserve `data/raw/` byte for byte. Store derived tables in `data/processed/` and figures under `reports/figures/`. Record provenance and exclusion counts in the notebook.

### Cleaning and preprocessing

District and crop spellings may contain extra spaces or mixed case. Irrigation area, fertilizer quantity and humidity may be unreported. The climate key is unique. Crop observations may repeat and spelling differences can prevent exact matches. Document what a blank means before changing it. Compare repeated identifiers against other fields. Keep the original value available when standardizing labels.

### Exploration, visualization and statistics

Are start years within the observation window? Which keys remain unmatched? State which records qualify for each comparison and show the sample size. Compare medians with means when extreme observations might shift the result. Seasonal box plots show rainfall spread. A crop-specific scatter plot explores yield and rain. Small multiples show regional area trends.

### Documentation and code quality

Describe any new units, assumptions and derived columns in the guide. Use descriptive Python names, small functions and clear exceptions. Keep imports together and use project-relative paths. Add Markdown before analytical cells to state the question and after them to explain the evidence. Clear stale output. Include text alternatives for new charts.

## Contribution opportunities

### Beginner

| Contribution title | Problem description | Expected outcome | Suggested files | Difficulty |
|---|---|---|---|---|
| Agricultural data cleaning | Which crop labels contain whitespace? | Crop field audit | `notebooks/AgriVision.ipynb` | Beginner |
| Climate data cleaning | Are weather fields stored consistently? | Climate type report | `notebooks/AgriVision.ipynb` | Beginner |
| Missing value handling | Which seasons lack irrigation records? | Missingness by season | `notebooks/AgriVision.ipynb` | Beginner |
| Duplicate record detection | Which crop IDs recur? | Duplicate comparison table | `notebooks/AgriVision.ipynb` | Beginner |
| State name normalization | Are state names consistent across files? | Shared state vocabulary test | `notebooks/AgriVision.ipynb` | Beginner |
| Crop name normalization | Which naming variants inflate crop diversity? | Crop alias register | `notebooks/AgriVision.ipynb` | Beginner |
| Historical production trends | Are reporting years comparable? | Longitudinal series with coverage | `notebooks/AgriVision.ipynb` | Beginner |
| Rainfall distribution analysis | Where is rainfall most variable? | Seasonal rainfall distributions | `notebooks/AgriVision.ipynb` | Beginner |
| Documentation improvements | Which assumptions affect yield interpretation? | Reporting season glossary | `data/DATASET.md` | Beginner |

### Intermediate

| Contribution title | Problem description | Expected outcome | Suggested files | Difficulty |
|---|---|---|---|---|
| Standardization of district names | Which district variants prevent matches? | District spelling map | `notebooks/AgriVision.ipynb` | Intermediate |
| Agricultural year validation | Are start years within the observation window? | Year validation checks | `src/validate.py` | Intermediate |
| Climate measurement validation | Do temperature extrema bracket the seasonal mean? | Climate exception report | `src/validate.py` | Intermediate |
| Dataset merging | Can each production row link to a weather cell? | Validated many-to-one integration | `notebooks/AgriVision.ipynb` | Intermediate |
| Unmatched record identification | Which keys remain unmatched? | Unmatched key inventory | `notebooks/AgriVision.ipynb` | Intermediate |
| Crop yield calculation | How much output corresponds to each hectare? | Tonnes per hectare with area guards | `notebooks/AgriVision.ipynb` | Intermediate |
| State-wise crop production | Which states account for most output within each crop? | Crop-specific totals | `notebooks/AgriVision.ipynb` | Intermediate |
| District-wise crop productivity | How do district yields vary within a season? | Weighted district comparison | `notebooks/AgriVision.ipynb` | Intermediate |
| Crop-wise performance comparison | Which crops show variable output per hectare? | Crop profiles with units | `notebooks/AgriVision.ipynb` | Intermediate |
| Seasonal production analysis | How does production change between seasons? | Seasonal chart with crop mix | `notebooks/AgriVision.ipynb` | Intermediate |
| Temperature variation analysis | How do temperature ranges vary by region? | District temperature bands | `notebooks/AgriVision.ipynb` | Intermediate |
| Rainfall and crop yield correlation | Does rainfall track yield within crops? | Paired association table with counts | `notebooks/AgriVision.ipynb` | Intermediate |
| Temperature and crop yield comparison | How do yields differ across temperature bands? | Stratified plot | `notebooks/AgriVision.ipynb` | Intermediate |
| Irrigation percentage calculation | Which areas rely heavily on irrigation? | Bounded irrigation shares | `notebooks/AgriVision.ipynb` | Intermediate |
| Irrigated and non-irrigated land comparison | How does output vary with irrigation coverage? | Coverage bands noting absent zero cases | `notebooks/AgriVision.ipynb` | Intermediate |
| Soil type analysis | How does soil composition differ across districts? | Soil coverage table | `notebooks/AgriVision.ipynb` | Intermediate |
| Crop diversity analysis | Which regions report diverse crops? | Distinct crop counts by year | `notebooks/AgriVision.ipynb` | Intermediate |
| Agricultural area utilization | How much land is reported by season? | Seasonal totals with double-count warning | `notebooks/AgriVision.ipynb` | Intermediate |
| Production outlier detection | Which tonnages are unusual for their crop? | Crop-specific outlier review | `notebooks/AgriVision.ipynb` | Intermediate |
| Regional climate comparison | Where do seasonal climates differ? | Regional profiles using unique weather keys | `notebooks/AgriVision.ipynb` | Intermediate |
| Processed dataset export | Can processed records retain both source IDs? | Linked export with provenance | `notebooks/AgriVision.ipynb` | Intermediate |
| Data quality validation | Can a duplicate climate key go unnoticed? | Join cardinality tests | `src/validate.py` | Intermediate |

### Advanced

| Contribution title | Problem description | Expected outcome | Suggested files | Difficulty |
|---|---|---|---|---|
| Join quality assessment | Does integration multiply production totals? | Before and after reconciliation | `notebooks/AgriVision.ipynb` | Advanced |
| Correlation heatmaps | Which continuous variables move together? | Annotated within-crop matrix | `notebooks/AgriVision.ipynb` | Advanced |
| Geographic visualizations | How does reported area vary spatially? | Map with documented geographic source | `notebooks/AgriVision.ipynb` | Advanced |
| Agricultural dashboard | How can readers explore seasonal comparisons? | Offline crop and season controls | `notebooks/AgriVision.ipynb` | Advanced |
| Annual production reports | Can annual summaries be regenerated? | Reproducible year report | `src/report.py` | Advanced |

## Testing and pull requests

Check irrigated land against planted area. Test duplicate climate keys and unmatched district spellings. Verify the temperature ordering and retain crop IDs. Test changed loader behavior with temporary inputs. Run the script and restart the notebook kernel before running all cells. Summarize analytical assumptions, list checks performed and explain any change in record counts.

Stage the files you edited. This example stages the main notebook. Adapt the path and the commit summary to your changes. Use `feat` for functionality, `fix` for corrections and `docs` for writing.

```sh
git status --short
git add notebooks/AgriVision.ipynb
git diff --cached --stat
git commit -m "feat: merge agricultural production and climate data"
git push -u origin feature/agrivision-dataset-merging
```

Open a pull request from your fork to the original domain repository. Include the question, method, validation evidence and limitations. Respond to maintainer feedback and push revisions to the same branch.

### Pull request checklist

- [ ] Python scripts and notebook cells run in sequence with documented dependencies.
- [ ] Source CSVs remain unchanged and derived files have clear provenance.
- [ ] Cleaning assumptions, exclusions and calculations are reproducible.
- [ ] Charts have titles, axis labels, units and accessible captions.
- [ ] Evidence supports the conclusions and causal claims are avoided.
- [ ] No confidential information, caches, temporary files or unrelated project changes are included.
- [ ] Documentation reflects the updated workflow.

## Responsible use and community conduct

Keep examples synthetic. Never add personal identifiers or attempt to identify individuals. Credit reused work and verify redistribution rights. Review methods respectfully, share reproducible examples and make room for contributors learning Python.
