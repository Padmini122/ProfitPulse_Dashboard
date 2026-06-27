import pandas as pd
import numpy as np
from datetime import datetime, timedelta
import os

# Set random seed for reproducibility
np.random.seed(42)

def generate_business_data(
    start_date='2022-01-01',
    end_date='2023-12-31',
    products=['Product A', 'Product B', 'Product C', 'Product D'],
    regions=['North', 'South', 'East', 'West']
):
    date_range = pd.date_range(start=start_date, end=end_date, freq='D')
    records = []
    
    for date in date_range:
        for product in products:
            for region in regions:
                # Base sales with seasonal and random effects
                month = date.month
                seasonal_factor = 1 + 0.2 * np.sin(2 * np.pi * month / 12)
                trend_factor = 1 + 0.0005 * (date - datetime(2022,1,1)).days
                
                base_sales = np.random.uniform(500, 3000) * seasonal_factor * trend_factor
                sales = max(100, round(base_sales))
                
                # Profit margin varies by product and region
                margin_base = {
                    'Product A': 0.25, 'Product B': 0.20,
                    'Product C': 0.15, 'Product D': 0.30
                }
                region_margin_adjust = {
                    'North': 0.02, 'South': -0.01, 'East': 0.00, 'West': 0.03
                }
                margin = margin_base[product] + region_margin_adjust[region] + np.random.uniform(-0.03, 0.03)
                margin = np.clip(margin, 0.05, 0.45)
                profit = round(sales * margin)
                
                # Customers count (correlated with sales)
                customers = int(np.random.uniform(5, 50) * (sales / 1000) ** 0.6)
                
                records.append({
                    'date': date.strftime('%Y-%m-%d'),
                    'product': product,
                    'region': region,
                    'sales': sales,
                    'profit': profit,
                    'customers': customers
                })
    
    df = pd.DataFrame(records)
    return df

def main():
    os.makedirs('data', exist_ok=True)
    df = generate_business_data()
    output_path = 'data/sample_business_data.csv'
    df.to_csv(output_path, index=False)
    print(f"Sample business data generated and saved to {output_path}")
    print(f"Shape: {df.shape}")
    print(f"Columns: {list(df.columns)}")
    print(f"Date range: {df['date'].min()} to {df['date'].max()}")

if __name__ == '__main__':
    main()