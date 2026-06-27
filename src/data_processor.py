import pandas as pd
import numpy as np

class DataProcessor:
    def __init__(self, filepath='data/sample_business_data.csv'):
        self.filepath = filepath
        self.df = None
        
    def load_data(self):
        """Load raw CSV and perform basic cleaning"""
        self.df = pd.read_csv(self.filepath)
        self.df['date'] = pd.to_datetime(self.df['date'])
        self.df.sort_values('date', inplace=True)
        self.df.reset_index(drop=True, inplace=True)
        return self.df
    
    def filter_data(self, start_date=None, end_date=None, products=None, regions=None):
        """Apply filters to the dataframe"""
        df_filtered = self.df.copy()
        
        if start_date:
            df_filtered = df_filtered[df_filtered['date'] >= pd.to_datetime(start_date)]
        if end_date:
            df_filtered = df_filtered[df_filtered['date'] <= pd.to_datetime(end_date)]
        if products and len(products) > 0:
            df_filtered = df_filtered[df_filtered['product'].isin(products)]
        if regions and len(regions) > 0:
            df_filtered = df_filtered[df_filtered['region'].isin(regions)]
            
        return df_filtered
    
    def calculate_kpis(self, df):
        """Compute Key Performance Indicators from filtered data"""
        if df.empty:
            return {
                'total_sales': 0,
                'total_profit': 0,
                'profit_margin': 0,
                'total_customers': 0,
                'avg_sales_per_customer': 0,
                'avg_daily_sales': 0,
                'num_days': 0
            }
        
        total_sales = df['sales'].sum()
        total_profit = df['profit'].sum()
        profit_margin = (total_profit / total_sales * 100) if total_sales > 0 else 0
        total_customers = df['customers'].sum()
        avg_sales_per_customer = total_sales / total_customers if total_customers > 0 else 0
        
        num_days = df['date'].nunique()
        avg_daily_sales = total_sales / num_days if num_days > 0 else 0
        
        return {
            'total_sales': total_sales,
            'total_profit': total_profit,
            'profit_margin': profit_margin,
            'total_customers': total_customers,
            'avg_sales_per_customer': avg_sales_per_customer,
            'avg_daily_sales': avg_daily_sales,
            'num_days': num_days
        }
    
    def get_time_series(self, df, freq='ME', agg='sales'):
        """
        Aggregate time series by month/week/day.
        Updated frequency: 'ME' instead of 'M' to avoid FutureWarning.
        """
        if df.empty:
            return pd.DataFrame()
        
        df_ts = df.set_index('date').resample(freq)[agg].sum().reset_index()
        return df_ts
    
    def get_product_performance(self, df, metric='sales'):
        """Aggregate performance by product"""
        if df.empty:
            return pd.DataFrame()
        return df.groupby('product')[metric].sum().sort_values(ascending=False).reset_index()
    
    def get_region_performance(self, df, metric='sales'):
        """Aggregate performance by region"""
        if df.empty:
            return pd.DataFrame()
        return df.groupby('region')[metric].sum().sort_values(ascending=False).reset_index()