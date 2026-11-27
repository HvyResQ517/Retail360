# Retail360

## End-to-End Retail Analytics Portfolio Project

### Live Interactive Application

[Launch the Retail360 Analytics Explorer](https://retail360-analytics.streamlit.app)

Explore the completed Python analytical results through an interactive multipage Streamlit application, including cancellation matching filters, customer risk segmentation, and dynamic customer-level visualization.

Retail360 is an end-to-end analytics project built from the public UCI Online Retail transaction dataset. The project follows one validated dataset through Excel, Orange, Tableau, and Python, using each tool only where it adds distinct analytical value.

The goal was not to produce the largest possible collection of charts. The goal was to build a defensible analytical workflow: clean the data, preserve meaningful exceptions, validate every tool handoff, investigate the business structure, communicate the findings clearly, and extend the analysis with reproducible code.

## Project at a Glance

- **541,909 transaction rows**
- **14 cleaned analytical fields**
- Source period: **December 1, 2010 through December 9, 2011**
- **38 countries**
- Four completed analytical phases: **Excel, Orange, Tableau, Python**
- Interactive application layer: **Streamlit**
- Cross-tool row-count validation maintained throughout the project

## Business Questions

Retail360 investigates several connected questions:

1. What does the transaction data reveal about revenue, products, geography, timing, and customer activity?
2. How do cancellations and unusual business records affect apparent performance?
3. Are extreme observations data errors, or do they represent structured business activity?
4. Can cancellation lines be systematically linked to plausible source transactions?
5. Which established customers show elevated cancellation behavior when frequency, financial impact, and absolute value are considered together?

## Data Foundation

The clean dataset is stored as `Retail360_Clean_Data.xlsx` and contains these 14 fields:

- InvoiceNo
- StockCode
- Description
- Quantity
- InvoiceDate
- UnitPrice
- CustomerID
- Country
- LineRevenue
- InvoiceStatus
- ActivityType
- BusinessCategory
- DayType
- DayName

### Important data-quality decisions

- Extreme values were investigated rather than automatically removed.
- Missing CustomerIDs were preserved rather than imputed.
- Business and accounting records were classified instead of forcing every row into a merchandise-sales interpretation.
- `LineRevenue` represents transaction-line net value and includes positive and negative activity.
- Saturday is absent from the source data, so the project's `Weekend` classification effectively represents Sunday rather than a conventional Saturday/Sunday weekend.
- December 2011 is partial because the source ends on December 9, 2011.

## Analytical Workflow

### 1. Excel: Data Preparation and Foundational Analysis

![Retail360 Excel Executive Dashboard](06_Visuals/Retail360_Excel_Executive_Dashboard.png)

Excel established the analytical foundation of Retail360.

Work included:

- Data cleaning and validation
- Business classification fields
- Baseline KPI analysis
- Product analysis
- Time analysis
- Geographic analysis
- Customer analysis
- Cancellation/outlier investigation
- Executive findings and dashboard development
- Creation of the portable clean-data handoff

The completed Excel phase established the definitions and business logic used by every downstream tool.

For portfolio inspection, `02_Excel/Retail360_Data_Sample.csv` provides a 500-row representative sample of the cleaned 541,909-row analytical dataset. Published results were calculated from the complete dataset, not from this sample. The full Excel analysis workbook and full clean-data workbook are retained locally rather than published in GitHub because both contain the complete transaction-level dataset.

### 2. Orange: Exploratory and Statistical Structure

Orange was used to investigate patterns that benefited from interactive statistical exploration.

Work included:

- Import and schema validation
- Numeric distribution analysis
- Outlier review
- Scatter-plot relationships
- Merchandise and non-Merchandise analytical branches
- Categorical distributions
- Mosaic relationship analysis
- Controlled Principal Component Analysis (PCA)
- PCA extreme-record validation

#### Controlled PCA

PCA was intentionally restricted to:

- Quantity
- UnitPrice
- LineRevenue

After normalization:

- **PC1 explained approximately 63.4% of variance**
- **PC2 explained approximately 33.3%**
- **PC1 + PC2 explained approximately 96.7%**

The component loadings supported two descriptive dimensions:

- **PC1: Transaction Scale / Revenue Movement**
- **PC2: Unit Price / Price Intensity**

PCA also independently rediscovered the paired extreme sale/cancellation records for the same customer and product, supporting the decision to retain extreme observations as structured business activity rather than discard them as arbitrary errors.

Transaction-level k-Means clustering was deliberately deferred because the PCA geometry was dominated by one dense central population plus sparse arms and extremes. Clustering would likely have emphasized magnitude and outlier structure rather than actionable business segmentation.

### 3. Tableau: Executive Analytics Dashboard

Tableau independently validated the same **541,909-row / 14-field** dataset before visualization.

The packaged workbook is:

`Retail360_Tableau_Analysis.twbx`

The final dashboard is:

**Retail360 | Executive Analytics Dashboard**

![Retail360 Executive Analytics Dashboard](06_Visuals/Retail360_Executive_Dashboard.png)

It includes:

- Monthly Net Revenue Trend
- Revenue by Business Category
- Revenue by Invoice Status
- International Net Revenue
- Top 10 Merchandise Products by Net Revenue

### Tableau design decisions

- GBP formatting is standardized for revenue.
- Blue represents positive Net Revenue; muted red represents negative/reversal activity where sign-based color adds meaning.
- December 2011 is excluded from the monthly trend because it contains only nine days of source data. This limitation is stated directly on the dashboard.
- The United Kingdom is excluded from the international comparison because its dominance prevents useful comparison among international markets.
- The product ranking first filters to `BusinessCategory = Merchandise` before calculating the Top 10, preventing postage and business-fee descriptions from being misrepresented as products.
- A BusinessCategory dashboard filter was tested and rejected. Although technically functional, low-frequency selections caused sparse views and unstable chart scales that reduced executive readability.

### Selected Tableau Findings

- Standard activity Net Revenue: **£10,644,560**
- Cancellation activity: **(£896,812)**
- Merchandise Net Revenue: **£9,792,709**
- Shipping / Postage: **£279,462**
- Financial / Business Fee: **(£247,692)**
- Manual Adjustment: **(£68,672)**

The top international markets outside the United Kingdom were led by the Netherlands, EIRE, Germany, France, and Australia.

The leading Merchandise product by Net Revenue was **REGENCY CAKESTAND 3 TIER**, at approximately **£164,762**.

## 4. Python: Reproducible Analytical Extensions

Python was used only after Excel, Orange, and Tableau were complete. Its purpose was to answer questions that benefited from systematic record matching, reproducible transformation, and customer-level segmentation.

The notebook is:

`05_Python/Retail360_Python_Analysis.ipynb`

### Python Analysis 1: Cancellation Matching

The dataset contains **9,288 cancellation lines**, of which **8,905** have CustomerID available for customer-based matching.

#### Exact candidate matching

An exact candidate required:

- Same CustomerID
- Same StockCode
- Same UnitPrice
- Equal-and-opposite Quantity
- Equal-and-opposite LineRevenue
- Standard transaction timestamp no later than the cancellation
- One-to-one use of Standard and cancellation rows

Within a conservative 30-day window:

- **2,145 exact candidate pairs**
- **£361,298.46** in absolute cancellation value

#### Partial Merchandise matching

Previously unmatched Merchandise cancellations were then tested for plausible partial reversals using:

- Same CustomerID
- Same StockCode
- Same UnitPrice
- Earlier/same-time Standard Merchandise line
- Standard Quantity at least as large as the cancelled quantity
- One-to-one row usage

Within 30 days:

- **3,315 partial candidate pairs**
- **£39,196.68** in absolute cancellation value

#### Combined higher-confidence result

- **5,460 candidate-matched cancellation lines**
- **58.79% of all cancellation lines**
- **61.31% of cancellation lines with CustomerID**
- **£400,495.14** in represented absolute cancellation value
- **65.51% of matchable cancellation value**

Exact matches explain much more financial value, while partial matches add greater row coverage.

These are **candidate relationships, not confirmed invoice lineage**. The source data does not contain an explicit field linking a cancellation to its originating invoice.

![Cancellation matching comparison](06_Visuals/Retail360_Cancellation_Matching.png)

### Python Analysis 2: Customer Cancellation Profiling

The source contains **4,372 identifiable customers**. To reduce unstable ratios from very low-activity customers, the customer profile uses an analytical cohort requiring:

- At least 5 unique invoices
- At least 20 transaction lines
- Positive observed revenue

This produces **1,338 eligible customers**.

Three cancellation dimensions were evaluated independently:

1. Cancellation-line rate
2. Cancellation-value rate relative to positive revenue
3. Absolute cancellation value

The cohort's 90th-percentile thresholds were:

- Cancellation-line rate: **8.66%**
- Cancellation-value rate: **7.59%**
- Absolute cancellation value: **£246.99**

### Customer Segmentation

- **42 customers (3.14%)** high on all three dimensions
- **86 (6.43%)** high on two dimensions
- **104 (7.77%)** high on one dimension
- **1,106 (82.66%)** below all three thresholds

This analysis demonstrates why cancellation behavior should not be reduced to one ranking. Customers can exhibit high cancellation frequency, high financial reversal intensity, or high absolute cancellation value without necessarily being extreme on the other dimensions.

![Customer cancellation profile](06_Visuals/Retail360_Customer_Cancellation_Profile.png)

## 5. Streamlit: Interactive Analytics Explorer

Streamlit extends Retail360 from a static portfolio into an interactive analytical application. The deployed app uses the validated Python analytical output workbooks rather than requiring the complete 541,909-row transaction dataset.

The multipage application includes:

- **Retail360 Overview:** project context, structural KPIs, tool progression, cancellation-matching summary, and customer-profile summary
- **Cancellation Matching:** Exact/Partial switching, maximum-hours filtering, minimum cancellation-value filtering, dynamic result counts, and business-readable candidate records
- **Customer Cancellation:** risk-segment filtering, dynamic customer counts, an interactive Plotly scatter plot, hover details, bubble sizing by cancellation value, and a business-readable customer table

The live application is available at [Retail360 Analytics Explorer](https://retail360-analytics.streamlit.app).

## Key Project Findings

### 1. Extreme transactions can be meaningful

The largest positive and negative Quantity/LineRevenue observations were traceable to paired high-magnitude sale/reversal activity for the same customer and product. Removing them automatically as outliers would have discarded legitimate business structure.

### 2. Quantity and revenue largely move together

Within Merchandise activity, Quantity has a strong relationship with LineRevenue, while UnitPrice behaves much more independently. PCA reinforced this separation between transaction scale and price intensity.

### 3. Rare categories can have large financial effects

Business categories with relatively few rows, including Financial / Business Fee and Manual Adjustment, can have disproportionately large financial effects. Frequency alone is not a sufficient measure of importance.

### 4. Cancellation frequency and cancellation value are different problems

Customer-level Python analysis shows that high cancellation-line frequency, high cancellation-value rate, and high absolute cancellation value identify overlapping but non-identical customer behaviors.

### 5. Exact reversals dominate matched financial value

Partial candidate matches add more transaction-line coverage, but exact candidate reversals account for most of the financially matched cancellation value.

### 6. Good analytics includes deciding what not to do

Several technically possible analyses were deliberately rejected:

- Transaction-level k-Means clustering in Orange
- Low-frequency interactive dashboard filtering in Tableau
- A third Python analysis without a distinct business question

These decisions reflect the project's emphasis on interpretability and analytical purpose rather than tool coverage.

## Project Structure

```text
Retail360/
├── README.md
├── 01_Data/
│   └── DATA_SOURCE.md
├── 02_Excel/
│   └── Retail360_Data_Sample.csv
├── 03_Orange/
│   └── Retail360_Orange_Analysis.ows
├── 04_Tableau/
│   └── Retail360_Tableau_Analysis.twb
├── 05_Python/
│   ├── Retail360_Python_Analysis.ipynb
│   ├── Retail360_Cancellation_Matching_Results.xlsx
│   └── Retail360_Customer_Cancellation_Profile.xlsx
├── 06_Streamlit/
│   ├── Retail360_Overview.py
│   ├── requirements.txt
│   ├── data/
│   │   ├── Retail360_Cancellation_Matching_Results.xlsx
│   │   └── Retail360_Customer_Cancellation_Profile.xlsx
│   └── pages/
│       ├── 1_Cancellation_Matching.py
│       └── 2_Customer_Cancellation.py
├── 06_Visuals/
│   ├── Retail360_Excel_Executive_Dashboard.png
│   ├── Retail360_Executive_Dashboard.png
│   ├── Retail360_Cancellation_Matching.png
│   └── Retail360_Customer_Cancellation_Profile.png
└── 07_Documentation/
    └── Retail360_Project_Journal_v4.0.docx
```

The public repository intentionally excludes the full derived clean workbook and the full Excel analysis workbook because both contain the complete transaction-level dataset. The 500-row CSV is provided only as a representative portfolio sample.

## Reproducibility

A reviewer can reproduce or inspect the project in stages:

1. Begin with `01_Data/DATA_SOURCE.md` for source and reconstruction guidance; obtain the public UCI Online Retail dataset separately.
2. Review `07_Documentation/Retail360_Project_Journal_v4.0.docx` for analytical definitions, decisions, and audit trail.
3. Open `03_Orange/Retail360_Orange_Analysis.ows` for exploratory/statistical workflow review.
4. Open `04_Tableau/Retail360_Tableau_Analysis.twbx` for the executive dashboard.
5. Run `05_Python/Retail360_Python_Analysis.ipynb` for cancellation matching and customer profiling.
6. Review the Python output workbooks for row-level and customer-level analytical results.

The Python notebook is designed to rebuild its analytical state from the clean dataset rather than depend on temporary runtime memory.

## Limitations

- The source dataset covers a limited historical period and ends on December 9, 2011.
- Saturday is absent from the source data.
- 135,080 transaction rows have missing CustomerID and cannot be assigned to a specific customer without introducing unsupported assumptions.
- Cancellation candidate matching is rule-based because no explicit original-invoice linkage field exists.
- The 30-day cancellation-matching window is a conservative project assumption used to improve candidate confidence, not a verified business policy.
- Customer eligibility and 90th-percentile thresholds are transparent Retail360 analytical design choices, not externally validated risk standards.
- Findings describe this dataset and should not be generalized to other retailers without additional evidence.

## Tools Demonstrated

- **Excel:** cleaning, classification, formulas, pivots, KPI analysis, executive reporting
- **Orange:** exploratory analysis, distributions, relationships, categorical analysis, PCA
- **Tableau:** dashboard design, filtering logic, visual hierarchy, business communication
- **Python / pandas:** reproducible validation, record matching, aggregation, segmentation
- **Matplotlib:** analytical visualization
- **Streamlit:** multipage analytical application, interactive filtering, dynamic KPIs, and Plotly visualization
- **Git/GitHub:** portfolio packaging and project documentation

## Project Status

**Analysis complete. GitHub portfolio published and Streamlit Analytics Explorer deployed.**

The four major analytical phases are complete:

- Excel ✅
- Orange ✅
- Tableau ✅
- Python ✅

The core portfolio pipeline is complete: Excel → Orange → Tableau → Python → Streamlit → GitHub.
