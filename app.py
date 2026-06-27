import streamlit as st
import pandas as pd
from datetime import datetime, timedelta
import os
import warnings
warnings.filterwarnings("ignore", category=FutureWarning)   # Optional: suppress any remaining warnings

# Import local modules
from src.data_processor import DataProcessor
from src.insights import BusinessInsights
from components.charts import kpi_card, line_chart, bar_chart, treemap, export_button

# Ensure sample data exists (for cloud deployment)
from data.generate_sample_business_data import main as generate_data
if not os.path.exists('data/sample_business_data.csv'):
    generate_data()

# Page config
st.set_page_config(page_title="Business Insights Dashboard", layout="wide", initial_sidebar_state="expanded")

# Custom CSS for mobile responsiveness
st.markdown("""
<style>
    .reportview-container .main .block-container {
        padding-top: 2rem;
        padding-bottom: 2rem;
    }
    @media (max-width: 768px) {
        .stMetric {
            font-size: 0.8rem;
        }
    }
</style>
""", unsafe_allow_html=True)

# ------------------------------
# Load and cache data
# ------------------------------
@st.cache_data
def load_data():
    processor = DataProcessor()
    df = processor.load_data()
    return processor, df

processor, full_df = load_data()

# ------------------------------
# Sidebar Filters
# ------------------------------
st.sidebar.header("🔍 Filter Data")

# Date range
min_date = full_df['date'].min().date()
max_date = full_df['date'].max().date()
start_date = st.sidebar.date_input("Start Date", min_date, min_value=min_date, max_value=max_date)
end_date = st.sidebar.date_input("End Date", max_date, min_value=min_date, max_value=max_date)

if start_date > end_date:
    st.sidebar.error("Start date must be before end date.")
    st.stop()

# Product and Region multi-select
all_products = full_df['product'].unique().tolist()
selected_products = st.sidebar.multiselect("Product(s)", all_products, default=all_products)

all_regions = full_df['region'].unique().tolist()
selected_regions = st.sidebar.multiselect("Region(s)", all_regions, default=all_regions)

# Apply filters
filtered_df = processor.filter_data(
    start_date=start_date,
    end_date=end_date,
    products=selected_products,
    regions=selected_regions
)

# Calculate KPIs
kpis = processor.calculate_kpis(filtered_df)

# ------------------------------
# Main Dashboard Title
# ------------------------------
st.title("📊 Interactive Business Insights Dashboard")
st.caption(f"Data period: {start_date} to {end_date} | {filtered_df.shape[0]} records")

# ------------------------------
# Section 1: KPI Overview
# ------------------------------
st.header("💡 KPI Overview")
col1, col2, col3, col4 = st.columns(4)

with col1:
    kpi_card("💰 Total Sales", kpis['total_sales'], format_type='currency')
with col2:
    kpi_card("💵 Total Profit", kpis['total_profit'], format_type='currency')
with col3:
    kpi_card("📈 Profit Margin", kpis['profit_margin'], format_type='percentage')
with col4:
    kpi_card("👥 Total Customers", kpis['total_customers'], format_type='number')

col5, col6 = st.columns(2)
with col5:
    kpi_card("⭐ Avg Sales per Customer", kpis['avg_sales_per_customer'], format_type='currency')
with col6:
    kpi_card("📅 Avg Daily Sales", kpis['avg_daily_sales'], format_type='currency')

# Actionable Insights
st.subheader("📌 Actionable Insights")
insights = BusinessInsights.actionable_insights(filtered_df, kpis)
for ins in insights:
    st.info(ins)

# ------------------------------
# Section 2: Sales Trends
# ------------------------------
st.header("📈 Sales Trends")

# Time series line chart
if not filtered_df.empty:
    agg_freq = st.radio("Aggregation", ["Daily", "Weekly", "Monthly"], horizontal=True, key="trend_agg")
    freq_map = {"Daily": "D", "Weekly": "W", "Monthly": "ME"}   # changed 'M' to 'ME'
    ts_df = processor.get_time_series(filtered_df, freq=freq_map[agg_freq], agg='sales')
    fig_trend = line_chart(ts_df, x='date', y='sales', title=f"Sales Trend ({agg_freq})", height=450)
    st.plotly_chart(fig_trend, use_container_width=True)
else:
    st.warning("No data for selected filters.")

# Year-over-Year Growth
st.subheader("Year-over-Year Growth")
yoy_df = BusinessInsights.yoy_growth(filtered_df)
if isinstance(yoy_df, pd.DataFrame) and not yoy_df.empty:
    fig_yoy = bar_chart(yoy_df, x='month', y='yoy_growth_pct', title="YoY Sales Growth (%) by Month")
    st.plotly_chart(fig_yoy, use_container_width=True)
else:
    st.info(yoy_df.iloc[0]['insight'] if not yoy_df.empty else "Insufficient data for YoY analysis.")

# ------------------------------
# Section 3: Product Performance
# ------------------------------
st.header("🏷️ Product Performance")

col_prod1, col_prod2 = st.columns(2)

with col_prod1:
    prod_perf = processor.get_product_performance(filtered_df, metric='sales')
    if not prod_perf.empty:
        fig_prod = bar_chart(prod_perf, x='product', y='sales', title="Total Sales by Product", height=400)
        st.plotly_chart(fig_prod, use_container_width=True)
    else:
        st.write("No product data")

with col_prod2:
    if not filtered_df.empty:
        fig_treemap_prod = treemap(filtered_df, path=['product', 'region'], values='sales', 
                                   title="Sales Contribution: Product → Region")
        st.plotly_chart(fig_treemap_prod, use_container_width=True)
    else:
        st.write("No data")

# Top & Bottom performers table
if not filtered_df.empty:
    performers = BusinessInsights.top_bottom_performers(filtered_df, group_col='product', metric='sales', top_n=3)
    st.subheader("🏅 Top & Bottom Products")
    col_t1, col_t2 = st.columns(2)
    with col_t1:
        st.markdown("**🔥 Top 3 Performers**")
        st.dataframe(performers['top'].rename(columns={'product': 'Product', 'sales': 'Sales ($)'}), use_container_width=True)
    with col_t2:
        st.markdown("**⚠️ Bottom 3 Performers**")
        st.dataframe(performers['bottom'].rename(columns={'product': 'Product', 'sales': 'Sales ($)'}), use_container_width=True)

# ------------------------------
# Section 4: Regional Analysis
# ------------------------------
st.header("🌎 Regional Analysis")

col_reg1, col_reg2 = st.columns(2)

with col_reg1:
    region_perf = processor.get_region_performance(filtered_df, metric='sales')
    if not region_perf.empty:
        fig_region = bar_chart(region_perf, x='region', y='sales', title="Total Sales by Region", height=400)
        st.plotly_chart(fig_region, use_container_width=True)
    else:
        st.write("No region data")

with col_reg2:
    if not filtered_df.empty:
        fig_treemap_reg = treemap(filtered_df, path=['region', 'product'], values='sales',
                                  title="Sales Contribution: Region → Product")
        st.plotly_chart(fig_treemap_reg, use_container_width=True)
    else:
        st.write("No data")

# ------------------------------
# Export Section
# ------------------------------
st.markdown("---")
st.subheader("📎 Data Export")
export_button(filtered_df, filename="business_insights_export.csv", button_label="📥 Download Filtered Data (CSV)")

st.caption("Dashboard built with Streamlit, Plotly, Pandas. Hover over charts for details. Use filters to drill down.")