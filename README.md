# 🛒 Indian E-Commerce Transaction Analysis

**Exploratory Data Analysis | Statistical Insights | Business Recommendations**

![Python](https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=white) ![Pandas](https://img.shields.io/badge/Pandas-150458?style=flat-square&logo=pandas&logoColor=white) ![NumPy](https://img.shields.io/badge/NumPy-013243?style=flat-square&logo=numpy&logoColor=white) ![Jupyter](https://img.shields.io/badge/Jupyter-F37626?style=flat-square&logo=jupyter&logoColor=white) ![Matplotlib](https://img.shields.io/badge/Matplotlib-Visualization-11557C?style=flat-square) ![SciPy](https://img.shields.io/badge/SciPy-Statistics-8CAAE6?style=flat-square&logo=scipy&logoColor=white)

A data analytics capstone exploring Indian e-commerce transactions to understand customer returns, delivery performance, payment preferences, regional revenue, customer behaviour and seasonal trends. The project transforms messy transaction data into structured, reproducible analysis and actionable business recommendations.

**C-DAC Kharghar, Navi Mumbai · PG-DBDA · Statistics & Data Insights**

[Explore the notebook](notebooks/capstone-eda.ipynb) · [Cleaning script](scripts/data_cleaning.py) · [Visualizations](visualizations/)

---

## 📊 Project at a Glance

| Dataset scope | Original features | Analysis period | Business analysis |
| :---: | :---: | :---: | :---: |
| ~2 million source records | 30 columns | 2022–2024 | 8 analytical modules |

| Business questions | Visualizations | Recommendations | PDF deliverables |
| :---: | :---: | :---: | :---: |
| 44 | 23 | 6 | 3 |

> **Analysis scope:** The pipeline is intended for the complete source dataset. The executed notebook and generated reports contain the actual number of loaded and retained records. The source dataset size above is the assignment specification, not a verified final row count.

## 🎯 Business Objectives

The analysis is designed to help an e-commerce platform answer five strategic questions:

- **Returns:** Which categories, regions and customer groups have higher return rates, and what factors are associated with returns?
- **Delivery:** Where are delivery delays occurring, and how are they associated with customer satisfaction?
- **Payments:** Which customers prefer COD or digital payments, and what could a shift to UPI save?
- **Revenue:** Which states and categories drive transaction value, and where are the opportunities for growth?
- **Customer retention:** How do spending, repeat purchases and loyalty membership vary across customer segments?

## 🧰 Tools & Technologies

| Technology | Purpose |
| --- | --- |
| Python | Data processing and analysis |
| Pandas & NumPy | Data cleaning, transformation, aggregation and numerical analysis |
| Matplotlib & Seaborn | Exploratory charts and statistical visualizations |
| SciPy | Hypothesis testing and correlation analysis |
| Jupyter Notebook | Reproducible analysis and documentation |
| Git & GitHub | Version control and project collaboration |

## 🔄 End-to-End Workflow

```mermaid
flowchart TD
    A[Raw transaction CSV] --> B[Data profiling]
    B --> C[Cleaning and validation]
    C --> D[Feature engineering]
    C --> E[Cleaned CSV]
    D --> F[Exploratory data analysis]
    F --> G[Statistical analysis]
    F --> H[Business visualizations]
    G --> I[Business recommendations]
    H --> I
    I --> J[PDF reports and executive summary]
```

## 🧹 Data Cleaning & Preparation

The cleaning pipeline handles common real-world data quality issues before performing analysis.

| Data quality issue | Cleaning approach |
| --- | --- |
| Duplicate transaction IDs | Detect and remove duplicate records |
| Missing values | Apply field-specific handling; preserve meaningful missing values |
| Inconsistent text and dates | Standardize categories, trim spaces and parse mixed date formats |
| Invalid discounts and prices | Correct invalid discounts and recalculate inconsistent final prices |
| Delivery date inconsistencies | Validate chronological order and recompute delivery duration |
| Return inconsistencies | Reconcile return-related fields using the documented return-flag policy |
| Invalid shipping, GST and extreme values | Identify anomalies and apply documented correction or flagging rules |

Derived features support transaction value, delivery time, return duration, customer spending, year/month and seasonal analysis. Cleaning decisions and before/after comparisons are exported for review.

## 🔍 Exploratory Data Analysis

| Module | Key areas explored |
| --- | --- |
| A. Return Analysis | Category and state return rates, return reasons, seller ratings and return windows |
| B. Delivery Performance | Seven-day delivery benchmark, category delays, interstate delivery, monsoon and ratings |
| C. Payment Analysis | COD, UPI, cards and other modes; state, segment and device preferences; potential cost savings |
| D. Regional Performance | State transaction value, average order value, customer count and growth opportunities |
| E. Category Performance | Category contribution, returns, ratings, shipping costs and seasonality |
| F. Customer Segmentation | AOV, observed spending, repeat purchases, loyalty and device preferences |
| G. Time Series Analysis | Monthly trends, seasonal peaks, weekday/weekend patterns, YoY growth and return seasonality |
| H. Anomaly Detection | Extreme prices, delayed deliveries, unusual sessions, zero GST and negative shipping costs |

## 📈 Visualization Gallery

A selection of charts produced by the analysis pipeline. See the [visualizations folder](visualizations/) for the full collection.

| Return rate by category | Payment mode distribution |
| :---: | :---: |
| ![Category return rate](visualizations/01_category_return_rate.png) | ![Payment distribution](visualizations/08_payment_distribution.png) |
| **Regional transaction value** | **Monthly transaction value trend** |
| ![Regional revenue](visualizations/11_regional_revenue.png) | ![Monthly revenue](visualizations/18_monthly_revenue.png) |

<details>
<summary><b>View additional charts</b></summary>

| Delivery by category | Customer spending |
| :---: | :---: |
| ![Category delivery](visualizations/06_category_delivery.png) | ![Customer LTV](visualizations/16_customer_ltv.png) |
| **Return seasonality** | **Price outliers** |
| ![Return seasonality](visualizations/20_return_seasonality.png) | ![Price outliers](visualizations/21_price_outliers.png) |

</details>

## 🧪 Statistical Methods

| Method | Business application |
| --- | --- |
| Descriptive statistics | Understand distributions, averages and variability |
| Median | Robust missing-value treatment |
| Chi-square test of independence | Test association between buyer state and return status |
| Point-biserial correlation | Examine seller rating and binary return status |
| Spearman correlation | Examine delivery duration and customer rating |
| Percentile analysis | Determine when 80% of observed returns occur |
| Interquartile range (IQR) | Identify potential product-price outliers |
| Year-over-year growth | Compare annual transaction value |

Statistical associations are interpreted as associations, not proof of causation.

## 💡 Business Recommendations & Financial Impact

The project evaluates practical opportunities in return reduction, delivery improvement, digital payment adoption, regional growth, customer retention and data quality. The notebook and PDF reports provide the calculated results and scenario assumptions.

**Example: COD-to-UPI conversion scenario**

```text
Potential annual gross savings = Annual COD transactions × 20% × assumed cost per COD transaction
```

Using the assignment's assumed COD handling cost of ₹50–₹100, the scenario estimates a savings range rather than a guaranteed financial outcome. Implementation costs and actual conversion rates may change realized savings.

## 📁 Repository Structure

```text
Indian-Ecommerce-Analysis/
├── data/                       # Local datasets (excluded from GitHub)
│   ├── ecommerce-transactions-raw.csv
│   └── ecommerce-transactions-cleaned.csv
├── notebooks/
│   └── capstone-eda.ipynb       # End-to-end analysis
├── scripts/
│   └── data_cleaning.py        # Reusable cleaning logic
├── reports/                    # Local generated PDFs and summary CSVs
│   ├── Data_Cleaning_Report.pdf
│   ├── EDA_Report.pdf
│   └── Executive_Summary.pdf
├── visualizations/             # Generated charts (PNG)
├── .gitignore
├── requirements.txt
└── README.md
```

The tree includes local files generated by the project. Large datasets and reports are excluded from GitHub under the current submission setup.

## 🚀 How to Run the Project

### 1. Clone the repository

```bash
git clone https://github.com/zaderugved30-hue/Indian-Ecommerce-Analysis.git
cd Indian-Ecommerce-Analysis
```

### 2. Install dependencies

Use a Python environment with sufficient available memory for the full dataset.

```bash
python -m pip install -r requirements.txt
```

### 3. Add the dataset

Obtain the original assignment CSV from its authorized source and place it at:

```text
data/ecommerce-transactions-raw.csv
```

The raw and cleaned datasets are not hosted in this repository.

### 4. Open Jupyter Notebook

```bash
python -m notebook
```

Open `notebooks/capstone-eda.ipynb`, check the data paths and run the cells sequentially. For full-dataset analysis, ensure the primary CSV loading step does not impose a row limit (`nrows`). Verify the row count and available memory before continuing.

### 5. Review the outputs

The notebook generates cleaned data, summary tables, charts and PDF reports in their corresponding folders. Review the actual record counts, cleaning log, statistical results and report layout after execution.

## 📄 Project Deliverables

| Deliverable | Location / access |
| --- | --- |
| Exploratory analysis notebook | [View notebook](notebooks/capstone-eda.ipynb) |
| Data cleaning script | [View script](scripts/data_cleaning.py) |
| Visualization collection | [View charts](visualizations/) |
| Cleaned dataset | Local `data/` directory |
| Data Cleaning Report | Local `reports/` directory; shared separately for submission |
| EDA Report | Local `reports/` directory; shared separately for submission |
| Executive Summary | Local `reports/` directory; shared separately for submission |

## ⚠️ Assumptions & Limitations

- **Delivery SLA:** Seven days is an analytical benchmark, not a verified promised delivery date.
- **Distance:** Same-state versus interstate shipping is a proxy; exact geographic distances are unavailable.
- **Regional segmentation:** Urban/rural classifications cannot be determined from state codes alone.
- **Revenue:** The assignment's formula (`final_price × quantity × 1.18`) represents gross transaction value, not verified net realized revenue or profit.
- **Profitability and tax:** Actual profit margins cannot be calculated without cost-of-goods data; complete category-specific GST rules are unavailable.
- **Customer lifetime value:** Observed spending over the dataset period is used as a CLV proxy, not a prediction of future lifetime value.
- **Financial scenarios:** Estimated impacts depend on the stated assumptions and do not establish guaranteed savings.

## 👨‍💻 About the Project

Created as part of the **PG-DBDA Statistics & Data Insights capstone at C-DAC Kharghar** to demonstrate practical data cleaning, exploratory data analysis, statistical reasoning, business interpretation and reproducible reporting.

**Skills demonstrated:** Python · Pandas · Data Cleaning · Exploratory Data Analysis · Statistics · Data Visualization · Business Analytics · Git & GitHub

---

*From raw transactions to business-ready insights.*
