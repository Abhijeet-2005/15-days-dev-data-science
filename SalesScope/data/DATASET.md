# Online Retail II

| Detail | Description |
| --- | --- |
| Author | Daqing Chen |
| Source | [UCI Machine Learning Repository · Online Retail II](https://archive.ics.uci.edu/dataset/502/online+retail+ii) |
| Period | 1 December 2009 to 9 December 2011 |
| Workbook | [online_retail_II.xlsx](raw/online_retail_II.xlsx) |
| Worksheets, in order | `Year 2009-2010` and `Year 2010-2011` |
| Currency | Pounds sterling (GBP, £) |
| License | [Creative Commons Attribution 4.0 International](https://creativecommons.org/licenses/by/4.0/) |

The workbook records purchases and cancellations at a UK online retailer selling gifts to customers including wholesalers. Each row describes an item on an invoice. Several items can belong to the same invoice.

## Field guide

The names below match the Excel headers. Expected types describe the meaning of the fields. Excel cells and the Python objects you read may vary in type.

| Original column | Expected type | Meaning |
| --- | --- | --- |
| `Invoice` | Numeric or text identifier | Transaction reference shared by lines on one invoice. A leading C denotes a cancellation. |
| `StockCode` | Numeric or text identifier | Retailer's product reference, which can include letters. |
| `Description` | Text | Item name recorded on the line. |
| `Quantity` | Integer | Number of units on this line, with the original sign. |
| `InvoiceDate` | Date and time | When the retailer issued the invoice. |
| `Price` | Decimal number | Price of one unit in GBP. |
| `Customer ID` | Numeric identifier | Reference assigned to a customer. |
| `Country` | Text | Customer's country of residence. |

## Source preservation

The bundled workbook is unchanged. Keep derived files in `data/processed/`. If the raw file is missing, download the [official UCI archive](https://archive.ics.uci.edu/static/public/502/online+retail+ii.zip) and restore `online_retail_II.xlsx` to `data/raw/` without resaving it in Excel.

The loader retains Excel values as Python objects, reads empty cells as missing and preserves literal text such as “NA”. It leaves the worksheets separate.

## Citation

Chen, D. (2012). *Online Retail II* [Dataset]. UCI Machine Learning Repository. [https://doi.org/10.24432/C5CG6D](https://doi.org/10.24432/C5CG6D).

When sharing the data or an adaptation, credit Daqing Chen, link to the source and license, and describe any changes.
