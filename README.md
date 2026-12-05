# Prévision de la demande e-commerce Maroc 2018

Statistical demand forecasting project analyzing 2018 Moroccan e-commerce sales (*Moroccan E-Commerce Sales and Orders (2018)* on Kaggle) to forecast unit demand over a 4-week (28-day) horizon using weekly seasonality (`m = 7`).

## Live Web Demo & Building Roadmap

- **Interactive Project Demo & Simulator:** https://shoussam.github.io/morocco-ecommerce-demand-forecasting-2018/
- **Building Roadmap, Mind Map & YouTube Library:** https://shoussam.github.io/morocco-ecommerce-demand-forecasting-2018/roadmap.html

## Folder Structure

```text
project/
├── data/
│   ├── raw/        # Original Kaggle CSV files (never modified)
│   └── clean/      # Cleaned dataset and aggregated daily/weekly time series
├── notebooks/      # Phase notebooks (01_cleaning, 02_eda, 03_forecasting)
├── reports/        # Exported charts, data quality report, final PDF & slides
├── web/
│   └── index.html  # Interactive Study Guide, Mind Map & YouTube Library
├── Cahier des charges – Prévision de la demande e-commerce Maroc 2018.docx
└── README.md
```

## Quick Start

1. Open `web/index.html` in your browser to explore the interactive mind map, Python code snippets, and curated YouTube tutorials.
2. Place the raw Kaggle CSV file(s) inside `data/raw/`.
3. Install dependencies in your Python environment:
   ```bash
   pip install pandas numpy matplotlib seaborn plotly statsmodels pmdarima streamlit
   ```
4. Work through the phases in order inside `notebooks/`:
   - **Phase 1:** Data cleaning & quality report
   - **Phase 2:** Exploratory Data Analysis (EDA)
   - **Phase 3:** Time-series preparation (STL, ADF, ACF/PACF)
   - **Phase 4:** Forecasting (Seasonal Naive, Holt-Winters, SARIMA, walk-forward validation)
   - **Phase 5:** Dashboard (Streamlit / Power BI) & final report
