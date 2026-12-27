# Contributing to AquaSense

A river reading taken after rain and a well reading taken in summer may differ for several reasons. Start with the station and collection date before comparing the chemistry. A district average can hide changes in which sources were sampled.

Contributors are welcome to combine analyses, improve code and documentation, add visualizations and propose new questions. Discuss assumptions in a GitHub issue or pull request so other contributors can reproduce the work.

## Understand the project and dataset

Read the [project guide](README.md) and [data dictionary](data/DATASET.md). The sampler draws dates across 2021–2025 and sites in 50 districts. Each site represents a source. Hardness varies by source, dissolved solids track hardness and conductivity tracks solids. Rainy months broaden surface turbidity. Temperature follows an annual cycle. Chloramine levels differ for municipal supply.

A station can be sampled repeatedly. Distinguish a repeat visit from a repeated sample ID. Results describe simulated measurements and cannot establish drinking water safety.

## Development setup and GitHub workflow

Fork the [domain repository](https://github.com/jitacm/15-days-dev-data-science). Replace YOUR-USERNAME with your GitHub handle. Use a short descriptive branch name with a prefix such as `feature/`, `fix/` or `docs/`.

```sh
git clone https://github.com/YOUR-USERNAME/15-days-dev-data-science.git
cd 15-days-dev-data-science/AquaSense
git switch -c feature/aquasense-ph-analysis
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

Open [the notebook](notebooks/AquaSense.ipynb), select the environment’s Python kernel and run the cells in order. The data files work offline after installation. If imports fail, check which Python the kernel uses.

## Project structure and changes

Use `src/` for reusable functions and `notebooks/` for investigations. New scripts, separate notebooks and visualization files can reduce merge conflicts. Paths in the table are suggestions and can include new modules. Preserve `data/raw/` byte for byte. Store derived tables in `data/processed/` and figures under `reports/figures/`. Record provenance and exclusion counts in the notebook.

### Cleaning and preprocessing

Mixed collection dates and spelling variants in source and district labels can split groups. Missing pH, sulphate and temperature readings are unknown. Document what a blank means before changing it. Compare repeated identifiers against other fields. Keep the original value available when standardizing labels.

### Exploration, visualization and statistics

Which months have the widest temperature range? Do rainy months show different river turbidity? State which records qualify for each comparison and show the sample size. Compare medians with means when extreme observations might shift the result. A histogram shows the shape of pH readings. Source box plots show turbidity spread. A station line chart exposes sampling gaps.

### Documentation and code quality

Describe any new units, assumptions and derived columns in the guide. Use descriptive Python names, small functions and clear exceptions. Keep imports together and use project-relative paths. Add Markdown before analytical cells to state the question and after them to explain the evidence. Clear stale output. Include text alternatives for new charts.

## Contribution opportunities

### Beginner

| Contribution title | Problem description | Expected outcome | Suggested files | Difficulty |
|---|---|---|---|---|
| Missing value treatment | Which sources have the most missing pH readings? | Coverage table by source | `notebooks/AquaSense.ipynb` | Beginner |
| Duplicate sample identification | Do repeated sample IDs have identical readings? | Conflict register by sample | `notebooks/AquaSense.ipynb` | Beginner |
| pH distribution analysis | How does pH spread vary across sources? | Density comparison with counts | `notebooks/AquaSense.ipynb` | Beginner |
| Turbidity distribution | How long is the upper tail of turbidity? | Quantile table in NTU | `notebooks/AquaSense.ipynb` | Beginner |
| Monthly measurement trends | How stable is monthly pH at repeat stations? | Time series with sampling gaps | `notebooks/AquaSense.ipynb` | Beginner |
| Histogram visualization | How does bin width affect the solids distribution? | Two histograms on shared axes | `notebooks/AquaSense.ipynb` | Beginner |
| Documentation improvements | Which assumptions are easy to miss? | Illustrated sampling glossary | `data/DATASET.md` | Beginner |

### Intermediate

| Contribution title | Problem description | Expected outcome | Suggested files | Difficulty |
|---|---|---|---|---|
| Standardization of location names | Which station labels disagree with district spelling? | Reviewed location crosswalk | `notebooks/AquaSense.ipynb` | Intermediate |
| Water hardness analysis | Where is typical hardness highest? | Median hardness by district | `notebooks/AquaSense.ipynb` | Intermediate |
| Conductivity comparison | Does conductivity vary among wells with similar solids? | Binned comparison in µS/cm | `notebooks/AquaSense.ipynb` | Intermediate |
| Temperature variation analysis | Which months have the widest temperature range? | Monthly range plot | `notebooks/AquaSense.ipynb` | Intermediate |
| Water source comparison | Which source groups have comparable sample coverage? | Source profiles with denominators | `notebooks/AquaSense.ipynb` | Intermediate |
| District-wise analysis | Which districts lack consecutive observations? | District coverage calendar | `notebooks/AquaSense.ipynb` | Intermediate |
| State-wise analysis | How does source mix vary between states? | Proportional state chart | `notebooks/AquaSense.ipynb` | Intermediate |
| Seasonal variation analysis | Do rainy months show different river turbidity? | Seasonal comparison using stated months | `notebooks/AquaSense.ipynb` | Intermediate |
| Outlier detection using IQR | Which readings exceed within-source IQR fences? | Flag register preserving extremes | `notebooks/AquaSense.ipynb` | Intermediate |
| Correlation matrix | Which numeric fields move together? | Matrix with pair counts | `notebooks/AquaSense.ipynb` | Intermediate |
| Correlation heatmap | Which associations depend on sparse measurements? | Annotated heatmap masking thin groups | `notebooks/AquaSense.ipynb` | Intermediate |
| Box plot analysis | Which sources show unusual sulphate ranges? | Box plots with labelled units | `notebooks/AquaSense.ipynb` | Intermediate |
| Multi-parameter comparison | How do hardness and solids relate across sources? | Faceted scatter plot | `notebooks/AquaSense.ipynb` | Intermediate |
| Measurement unit validation | Can concentration and conductivity fields be confused? | Unit checks against schema | `src/validate.py` | Intermediate |
| Statistical summary reports | What context does a station summary need? | Reusable report with coverage notes | `src/report.py` | Intermediate |
| Processed dataset export | Can a cleaned copy retain sample lineage? | Export with row audit | `notebooks/AquaSense.ipynb` | Intermediate |

### Advanced

| Contribution title | Problem description | Expected outcome | Suggested files | Difficulty |
|---|---|---|---|---|
| Data quality scoring | Which samples have limited measurement coverage? | Transparent completeness rubric | `notebooks/AquaSense.ipynb` | Advanced |
| Interactive dashboard | How can readers explore a station over time? | Offline filterable notebook view | `notebooks/AquaSense.ipynb` | Advanced |

## Testing and pull requests

Confirm each station maps to a consistent district and source. Test pH boundaries and verify concentration units before combining fields. Test changed loader behavior with temporary inputs. Run the script and restart the notebook kernel before running all cells. Summarize analytical assumptions, list checks performed and explain any change in record counts.

Stage the files you edited. This example stages the main notebook. Adapt the path and the commit summary to your changes. Use `feat` for functionality, `fix` for corrections and `docs` for writing.

```sh
git status --short
git add notebooks/AquaSense.ipynb
git diff --cached --stat
git commit -m "feat: add water quality distribution analysis"
git push -u origin feature/aquasense-ph-analysis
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
