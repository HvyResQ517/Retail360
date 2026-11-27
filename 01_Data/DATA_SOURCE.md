# Retail360 Data Source

## Source Dataset

Retail360 is based on the **Online Retail** dataset from the **UCI Machine Learning Repository**.

- Dataset: Online Retail
- Source: UCI Machine Learning Repository
- Source page: https://archive.ics.uci.edu/dataset/352/online-retail
- Donated to UCI: November 5, 2015
- Source instances: 541,909
- Source period: December 1, 2010 through December 9, 2011
- Business context: transactions from a UK-based, registered non-store online retailer
- Currency: pound sterling for UnitPrice

UCI describes the source as transactional data for a UK-based non-store online retailer and notes that many customers are wholesalers.

## Original Fields Used

Retail360 begins from the following source fields:

| Field | Role in Retail360 |
|---|---|
| InvoiceNo | Transaction/invoice identifier; invoice numbers beginning with `C` are treated as cancellations |
| StockCode | Product/item identifier |
| Description | Product/item description |
| Quantity | Item quantity on the transaction line |
| InvoiceDate | Transaction date and time |
| UnitPrice | Unit price in pounds sterling |
| CustomerID | Customer identifier when available |
| Country | Customer country |

## Retail360 Clean Analytical Dataset

The working analytical handoff is named:

`Retail360_Clean_Data.xlsx`

The clean dataset contains:

- **541,909 transaction rows**
- **14 fields**

The row count was independently validated in Excel, Orange, Tableau, and Python.

### Retail360 fields

The original transaction fields are retained and supplemented with analytical fields created during the project:

1. InvoiceNo
2. StockCode
3. Description
4. Quantity
5. InvoiceDate
6. UnitPrice
7. CustomerID
8. Country
9. LineRevenue
10. InvoiceStatus
11. ActivityType
12. BusinessCategory
13. DayType
14. DayName

### Derived fields

**LineRevenue**  
Transaction-line value used throughout the project. It preserves positive and negative financial activity rather than treating every line as a positive sale.

**InvoiceStatus**  
Classifies invoice activity as Standard or Cancellation using the invoice structure.

**ActivityType**  
Provides a business-facing classification of transaction activity.

**BusinessCategory**  
Separates Merchandise from special business/accounting categories such as Shipping / Postage, Manual Adjustment, Financial / Business Fee, Discount, Non-Revenue Merchandise, and Gift Voucher activity where applicable.

**DayType** and **DayName**  
Support time-based analysis. Saturday is absent from the source data, so `Weekend` effectively represents Sunday in this dataset and should not be interpreted as a conventional Saturday/Sunday weekend.

## Data-Quality Decisions

Retail360 intentionally preserves several features that could otherwise be removed during aggressive cleaning:

- Extreme Quantity and LineRevenue values were investigated rather than automatically deleted.
- Missing CustomerIDs were preserved rather than imputed.
- Product, postage, fee, adjustment, discount, and other non-Merchandise records were classified rather than forced into one generic sales category.
- Negative transaction activity was retained because cancellations and other reversals are analytically meaningful.
- December 2011 is treated as a partial month because the source ends on December 9, 2011.

Python validation identified:

- 1,454 missing Description values
- 135,080 missing CustomerID values
- 0 missing values in the remaining Retail360 fields


## Representative Portfolio Sample

The public repository includes:

`02_Excel/Retail360_Data_Sample.csv`

This CSV contains **500 real rows** sampled from the cleaned Retail360 analytical dataset and preserves all **14 Retail360 fields**. It is provided so reviewers can inspect the schema and representative transaction structures directly in GitHub without downloading the full dataset.

The sample includes Standard and Cancellation activity, all seven BusinessCategory values, multiple countries, and records with both known and missing CustomerID values. It contains no synthetic records.

**Important:** the sample is for portfolio inspection only. All published Retail360 results were calculated from the complete **541,909-row** cleaned dataset, not from the 500-row sample.

## Why the Full Clean Workbook Is Not Included in the Portfolio Repository

The GitHub portfolio is designed to emphasize the analytical work rather than redistribute a large derivative copy of a publicly available dataset. The full clean-data workbook and full Excel analysis workbook are therefore retained locally; both contain the complete transaction-level analytical population.

The repository therefore documents the source and provides the analytical artifacts, notebook, workflows, visualizations, and project journal without requiring the full 541,909-row clean workbook to be stored in GitHub.

Anyone reviewing the project can obtain the original Online Retail dataset from UCI and use the project documentation to understand the Retail360 transformations and analytical logic.

## Reproducibility Notes

The completed project preserves the same validated transaction population across tools:

- Excel: 541,909 rows
- Orange: 541,909 instances
- Tableau: 541,909 rows
- Python: 541,909 rows

For the Python workflow, `Retail360_Python_Analysis.ipynb` expects the clean workbook as its analytical input. The notebook validates row count, column count, schema, missing values, numeric boundaries, date range, and categorical cardinalities before beginning substantive analysis.

## Important Limitations

- The dataset represents one historical online retailer and should not be generalized to other retailers without additional evidence.
- The source period is limited to December 1, 2010 through December 9, 2011.
- Missing CustomerIDs prevent some transaction lines from being included in customer-level analysis.
- The source does not provide an explicit field linking cancellation lines to their originating sale lines; Retail360 Python cancellation matching therefore produces rule-based candidate relationships rather than confirmed invoice lineage.
- Retail360's 30-day cancellation-matching window, customer eligibility criteria, and 90th-percentile segmentation thresholds are project-specific analytical design choices, not externally validated business policies.

## Source Citation

Chen, D., Sain, S. L., & Guo, K. (2015). **Online Retail [Dataset].** UCI Machine Learning Repository.

Source: https://archive.ics.uci.edu/dataset/352/online-retail
