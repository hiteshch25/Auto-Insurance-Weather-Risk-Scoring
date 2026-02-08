# Auto Insurance Risk Scoring: Weather Impact Analysis 🌧️🚗

![Python](https://img.shields.io/badge/Python-3.x-blue?style=for-the-badge&logo=python)
![SQL](https://img.shields.io/badge/SQL-SQLite-orange?style=for-the-badge&logo=sqlite)
![Power BI](https://img.shields.io/badge/Power_BI-Ready-yellow?style=for-the-badge&logo=powerbi)

### 📊 Executive Summary
This project challenges the standard insurance assumption that "severe weather" is the primary driver of accident risk. By building an ETL pipeline that correlates **150,000+ internal accident records** (from Miami, FL) with **historical weather API data**, this analysis reveals a critical insight for risk pricing models.

**Key Finding:** "Light Rain" (Drizzle) conditions accounted for **26x more accidents** than "Heavy Storms," suggesting that drivers often underestimate the risk of mild weather, leading to higher claim frequencies.

---

### 📷 Project Visuals
**Risk Distribution Analysis** *The chart below is generated automatically by the `src/analysis.py` script.*

![Risk Analysis Chart](visuals/risk_chart.png)

---

### 🛠️ Tech Stack & Architecture

| Component | Tool | Description |
| :--- | :--- | :--- |
| **ETL Pipeline** | Python (Pandas) | Extracts 3GB+ raw data, filters for target city, and cleans null values. |
| **Enrichment** | Open-Meteo API | Fetches historical hourly weather (precipitation & visibility) for specific crash timestamps. |
| **Database** | SQLite | Stores the merged "Risk Table" for querying. |
| **Analysis** | Python (Seaborn) | Statistically compares accident frequency across weather conditions. |

**Project Structure:**
```text
Auto-Insurance-Weather-Risk-Scoring/
├── data/
│   ├── raw/                  # Raw CSVs (GitIgnored)
│   └── processed/            # SQLite Database (insurance_risk.db)
├── src/
│   ├── etl_pipeline.py       # Main script: Extracts, Cleans, and Enriches data
│   └── analysis.py           # Analytics script: Generates charts and insights
├── visuals/                  # Output images for the README
├── requirements.txt          # Python dependencies
└── README.md                 # Project Documentation

🚀 How to Run This Project
1. Clone the Repository

Bash
git clone [https://github.com/YOUR_USERNAME/Auto-Insurance-Weather-Risk-Scoring.git](https://github.com/YOUR_USERNAME/Auto-Insurance-Weather-Risk-Scoring.git)
cd Auto-Insurance-Weather-Risk-Scoring
2. Install Dependencies

Bash
pip install -r requirements.txt
3. Run the ETL Pipeline
This script will load the raw data, fetch weather info from the API, and save it to the database.

Bash
python src/etl_pipeline.py
4. Generate the Analysis
This script queries the database and updates the risk_chart.png visualization.

Bash
python src/analysis.py