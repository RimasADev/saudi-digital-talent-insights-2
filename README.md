# 📊 Saudi Digital Talent Insights (v2)

An interactive dashboard that explores **five years of Saudi labour market data (2022–2026)** from the General Authority for Statistics (GASTAT): unemployment, participation, fields of study and wages, with a focus on ICT graduates.

🔗 **Live dashboard:** [Open on Streamlit](https://pro931-saudi-digital-talent-insights-2-app-rcxhgz.streamlit.app)

---

## 🔍 Highlights
- Merged **5 GASTAT Excel reports (200+ tables)** into one clean, tidy dataset of ~18,700 rows
- ICT graduates had the **highest unemployment rate of all fields of study in 2026 (10.4%)**
- Filters for **nationality** (Saudi / Non-Saudi / Total) and **sex**

## 📈 Dashboard Sections
| Tab | What it shows |
|---|---|
| **KPIs** | Latest unemployment rate, participation rate, ICT graduate unemployment and average bachelor's wage, with year-over-year change |
| 📈 **Trends** | Quarterly unemployment and participation rates, and the gender gap |
| 🎓 **Fields of study** | Unemployment rate by specialization |
| 💰 **Wages** | Average monthly wage by education level |
| 🔎 **Explore all tables** | Browse any GASTAT table and download it as CSV |

## 🛠️ Tech Stack
Python · Pandas · Plotly · Streamlit

## 📂 Project Files
| File | Description |
|---|---|
| `app.py` | Streamlit dashboard |
| `labor_market_clean.csv` | Cleaned dataset (all years and tables in one long-format file) |
| `requirements.txt` | Python dependencies |

## ▶️ Run Locally
```bash
pip install -r requirements.txt
streamlit run app.py
```

## 📂 Data Source
**GASTAT — Labour Market Statistics**, Q2 of each year (2022–2026). Figures are survey-based estimates.

> Earlier version focused on women in ICT: [saudi-digital-talent-insights](https://github.com/RimasADev/saudi-digital-talent-insights)

## 👩‍💻 Author
**Rimas Abdulrhman** · Data Analyst · [GitHub](https://github.com/RimasADev)
