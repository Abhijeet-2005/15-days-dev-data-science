# Working on SeismoScope

A global catalogue groups events from different instruments and networks. Students of geoscience can compare depth and magnitude while retaining the reporting network, magnitude scale and uncertainty behind each record.

## Local setup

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

## Reading the code

Trace `download_data.py` into `src/data_loader.py`, then `src/preprocessing.py`. The analytical modules magnitude_analysis, temporal_analysis, earthquake_map feed the Streamlit pages. Compare the terminal output with the unfiltered dashboard before interpreting a difference. Read the [data notes](data/README.md) first.

Convert ISO timestamps to UTC. The unrestricted view retains missing magnitudes, while a numeric interval requires a known value. Means and medians skip unknown values. The monthly chart groups UTC calendar labels with reports. Each map page holds at most 500 events with valid coordinates, newest first.

## Integrity and reproducibility

Protect the raw file and its metadata. Use separate frames for transformations. Record the snapshot digest, environment, filters and commands used. Never publish personal information or unredact text. Keep local experiments, credentials and environment folders out of Git.

Median depth is the middle ordered depth, or the mean of two central depths. For 5 and 9 km it is 7 km. An arithmetic mean of logarithmic magnitudes does not measure released energy.

Independently check the units and denominators on a small example. Report unexpected and null results honestly. Monitoring density varies by region. Magnitude types differ and uncertainties vary. Historical counts provide neither forecasts nor alerts. Negative depths can reflect reference levels.

## Code and presentation

Follow PEP 8, use descriptive names and type annotations on public interfaces. Document inputs, units, missing-value behavior and return values in function docstrings. Keep calculations independent of Streamlit. Scope cache keys to the input data. Show clear messages for empty selections. Use meaningful axis names, readable contrast and legends that remain understandable without color.

Open `notebooks/SeismoScope.ipynb` using `python -m jupyter notebook`. Restart and run all cells in order. Preserve relative paths and avoid unrelated notebook metadata changes.

## Verification and communication

Run `python -m pytest` from this folder, then repeat the relevant [manual checks](README.md#testing). Compare full and filtered views, including narrow screens. For a reproducible report, give the operating system, interpreter, command, input selection, expected behavior and observed behavior. Include a short sanitized traceback where useful.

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

Keep related work together. Avoid duplicate reports, unrelated formatting edits and splitting related changes into redundant submissions. Use a concise imperative subject and a body explaining why the change matters.

## Pull request description

- **Context** — observed behavior and related discussion
- **Change** — affected modules and rationale
- **Reproduction** — environment, snapshot, commands and selections
- **Verification** — test results and known limitations
- **Evidence** — sanitized screenshots for visual changes or independent calculations, units and denominators for analytical changes

Address review comments respectfully, explain disagreements with evidence and push revisions to the same branch. Keep discussion focused on the work. Submit original work you can explain. Limit reliance on generated code, disclose material assistance and independently check every calculation and citation. Never share sensitive source text with an external assistant.
