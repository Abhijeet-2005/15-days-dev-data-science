# SalesScope
## Retail Sales Data Analysis

**JIT ACM 15 Days Dev Challenge 2026**  
**Domain: Data Science** · **Difficulty: Beginner**

## Project Overview

Explore two years of retail activity through individual invoice lines. Start with the [SalesScope notebook](notebooks/SalesScope.ipynb) to inspect the original worksheets. Then choose a question about products, customers or sales to investigate.

## Problem Statement

A UK retailer wants to understand what customers buy, how demand varies by country and when sales change. How can the retailer use its transaction records to answer these questions while accounting for cancellations and incomplete information?

## Objectives

- Understand what a single invoice line represents.
- Assess the reliability of the records before drawing conclusions.
- Describe retail patterns and communicate the evidence behind a recommendation.

## Technology Stack

| Tools | Purpose |
| --- | --- |
| Python 3, Jupyter Notebook, IPykernel | Run the notebook interactively |
| Pandas, OpenPyXL | Read individual Excel worksheets |
| NumPy | Work with numerical data |
| Matplotlib, Seaborn | Create charts during analysis |

## Dataset Information

[Online Retail II](https://archive.ics.uci.edu/dataset/502/online+retail+ii) contains 1,067,371 records from 1 December 2009 to 9 December 2011. The original workbook is included in `data/raw/`. Its two worksheets are `Year 2009-2010` and `Year 2010-2011`. Prices are in pounds sterling (GBP).

## Dataset Attributes

| Field | Meaning |
| --- | --- |
| `Invoice` | Transaction reference |
| `StockCode` | Product identifier |
| `Description` | Product name |
| `Quantity` | Units on the invoice line |
| `InvoiceDate` | Invoice date and time |
| `Price` | Unit price in GBP |
| `Customer ID` | Customer reference |
| `Country` | Customer's country of residence |

See the [dataset guide](data/DATASET.md) for field types, identifier conventions and source details.

## Project Structure

```text
SalesScope/
├── data/
│   ├── raw/
│   │   └── online_retail_II.xlsx
│   ├── processed/
│   │   └── .gitkeep
│   └── DATASET.md
├── notebooks/
│   └── SalesScope.ipynb
├── src/
│   └── load_data.py
├── reports/
│   └── figures/
│       └── .gitkeep
├── requirements.txt
└── README.md
```

## Getting Started

Use Python 3.11 or 3.12 with pip. From the repository root, open a terminal and run

```sh
cd SalesScope
```

## Installation

Choose the commands for your system. Activate the environment again when you open a new terminal.

**Windows PowerShell**

```powershell
py -3 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

**Linux and macOS**

```sh
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

## Running the Notebook

With the environment active, launch Jupyter from `SalesScope/`.

```sh
python -m notebook notebooks/SalesScope.ipynb
```

In VS Code, open the notebook with the Python and Jupyter extensions installed. Use **Select Kernel** to choose the project’s `.venv` interpreter.

Run sections 1–9 in order. The preview reads each full worksheet, so allow time for both tables to appear. It releases each table after displaying five rows and retaining its dimensions and headers.

For a single worksheet on a computer with limited memory, run through section 6 and use the following in a notebook cell. Use the other sheet name to work with the second period.

```python
sheet = load_sheet("Year 2009-2010")
```

## Existing Functionality

- Checks the workbook path and lists the available sheets.
- Loads one named worksheet at a time through a reusable Python function.
- Displays five rows per sheet, dimensions and original column names.

## Contribution Opportunities

| Area | Questions or tasks to explore |
| --- | --- |
| Data quality | Investigate missing fields, repeated lines, cancellations, unusual quantities and prices. |
| Preparation | Review field types, reconcile the worksheets and document cleaning decisions. |
| Feature engineering | Design useful measures of order size, purchase timing or customer activity. |
| Descriptive statistics | Describe typical values, variation and relationships between fields. |
| Sales | Compare revenue across periods and investigate seasonal demand. |
| Products | Compare demand and returns across products. |
| Customers | Explore repeat purchases and spending patterns. |
| Geography | Compare customer activity and sales across countries. |
| Visualization and reporting | Create clear charts, explain limitations and propose business actions. |
| Project improvements | Improve validation, memory use, documentation or notebook readability. |

## Expected Learning Outcomes

You’ll practise reading multi-sheet Excel files, distinguishing invoice lines from orders, documenting data decisions and explaining retail patterns with descriptive statistics and charts.

## Dataset Attribution

Chen, D. (2012). *Online Retail II* [Dataset]. UCI Machine Learning Repository. [DOI 10.24432/C5CG6D](https://doi.org/10.24432/C5CG6D).

The original workbook by Daqing Chen is distributed unchanged under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Retain attribution and identify any changes when sharing derived data.

## Contribution Guidelines

1. Check GitHub Issues for related work. Describe your question or proposed improvement in an issue.
2. Work on a focused branch. Keep the raw workbook unchanged. Use `data/processed/` for derived data and `reports/figures/` for figures.
3. Test your changes from a fresh kernel. Clear notebook outputs before committing and exclude local environments, caches and checkpoints.
4. Open a pull request linking the issue. Explain your changes, assumptions and how reviewers can reproduce your work.
