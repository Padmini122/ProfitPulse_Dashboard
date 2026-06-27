# 📊 ProfitPulse Dashboard – Interactive Business Insights

A production‑ready dashboard that turns raw sales data into **actionable business insights** using **Streamlit**, **Pandas**, and **Plotly**.  
It helps decision‑makers spot trends, compare performance, and identify growth opportunities — all with interactive filters and clear visualisations.

---

## ✨ Features

- **KPI Overview** – Total Sales, Profit, Margin, Customers, and derived metrics (Avg Sales per Customer, Avg Daily Sales).  
- **Sales Trends** – Line chart with daily/weekly/monthly aggregation + Year‑over‑Year growth analysis.  
- **Product Performance** – Bar chart, treemap (product → region), and a table of Top/Bottom performers.  
- **Regional Analysis** – Bar chart and treemap (region → product) to spot geographic strengths.  
- **Actionable Insights** – Automatic trend detection and plain‑English recommendations (e.g., "increase marketing", "review pricing").  
- **Data Export** – Download filtered data as CSV for further analysis.  
- **Responsive UI** – Works seamlessly on desktop, tablet, and mobile devices.  

---

## 🚀 Live Demo

> *Deploy on Streamlit Cloud and share your own URL!*  
> Example: `https://profitpulse-dashboard.streamlit.app`

---

## 🗂️ Project Structure
ProfitPulse_Dashboard/
├── data/
│ └── generate_sample_business_data.py # Generates synthetic daily sales data (2022–2023)
├── src/
│ ├── data_processor.py # Data loading, cleaning, filtering, KPI calculations
│ └── insights.py # Trend detection, YoY growth, top/bottom performers, actionable insights
├── components/
│ └── charts.py # Reusable Plotly chart components (KPI cards, line, bar, treemap, export)
├── app.py # Main Streamlit dashboard application
├── requirements.txt # Python dependencies (pinned for compatibility)
├── runtime.txt # Specifies Python 3.11 for Streamlit Cloud
└── README.md # This file

text

---

## 🛠️ Tech Stack

| Category | Tools |
|----------|-------|
| Data Processing | Python, Pandas, NumPy |
| Machine Learning | Scikit‑learn (Linear Regression for trend detection) |
| Visualisation | Plotly (interactive charts) |
| Dashboard Engine | Streamlit |
| Deployment | Streamlit Cloud |

---

## 🏃 How to Run Locally

### 1. Clone the repository (or download the source)
```bash
git clone https://github.com/Padmini122/ProfitPulse_Dashboard.git
cd ProfitPulse_Dashboard
2. Create a virtual environment (recommended)
bash
python -m venv venv
source venv/bin/activate          # Linux/macOS
# or
.\venv\Scripts\Activate           # Windows PowerShell
3. Install dependencies
bash
pip install -r requirements.txt
4. Generate sample data (the script creates data/sample_business_data.csv)
bash
python data/generate_sample_business_data.py
5. Launch the dashboard
bash
streamlit run app.py
Your default browser will open at http://localhost:8501.

☁️ Deploy to Streamlit Cloud
Push your code to a GitHub repository (like Padmini122/ProfitPulse_Dashboard).

Go to share.streamlit.io and sign in with GitHub.

Click "New app" and select your repository, branch (master or main), and main file (app.py).

Set a custom subdomain (optional) and click Deploy.

The included runtime.txt ensures Python 3.11 is used, avoiding compatibility issues with Python 3.14+.

📈 How Insights Help Decision‑Making
Insight	Action
Sales trend (up/down/stable)	Adjust marketing budgets, inventory, or pricing strategy.
Top/Bottom products	Focus resources on winners; fix or discontinue underperformers.
Profit margin alerts	If low → review costs or raise prices; if high → consider expansion.
Regional hotspots	Replicate successful tactics from strong regions to weaker ones.
YoY growth	Identify seasonal patterns and plan campaigns accordingly.
🧪 Sample Data
The included generator creates synthetic data for two years (2022–2023) with:

4 products – Product A, B, C, D

4 regions – North, South, East, West

Daily records – sales, profit, number of customers

You can replace it with your own CSV as long as it has the same column names:
date, product, region, sales, profit, customers.

📦 Requirements

Packages listed in requirements.txt

🤝 Contributing
Contributions are welcome!
Fork the repository, make your changes, and submit a pull request.
