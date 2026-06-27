import pandas as pd
import numpy as np
from sklearn.linear_model import LinearRegression

class BusinessInsights:
    
    @staticmethod
    def yoy_growth(df, date_col='date', value_col='sales'):
        """Calculate Year-over-Year growth (monthly comparison)"""
        if df.empty:
            return pd.DataFrame()
        
        df_copy = df.copy()
        df_copy['year'] = df_copy[date_col].dt.year
        df_copy['month'] = df_copy[date_col].dt.month
        monthly = df_copy.groupby(['year', 'month'])[value_col].sum().reset_index()
        
        # Pivot to get previous year
        monthly_pivot = monthly.pivot(index='month', columns='year', values=value_col).reset_index()
        years = sorted(monthly_pivot.columns[1:])
        if len(years) < 2:
            return pd.DataFrame({'insight': ['Insufficient data for YoY comparison']})
        
        prev_year = years[-2]
        curr_year = years[-1]
        monthly_pivot['yoy_growth_pct'] = (monthly_pivot[curr_year] - monthly_pivot[prev_year]) / monthly_pivot[prev_year] * 100
        monthly_pivot = monthly_pivot[['month', 'yoy_growth_pct']].dropna()
        return monthly_pivot
    
    @staticmethod
    def detect_trend(df, date_col='date', value_col='sales'):
        """Detect overall trend using linear regression on monthly aggregated data"""
        if df.empty or len(df) < 2:
            return {'trend_direction': 'stable', 'slope': 0, 'growth_rate_pct': 0}
        
        # Aggregate by month – use 'ME' instead of 'M'
        df_monthly = df.set_index(date_col).resample('ME')[value_col].sum().reset_index()
        df_monthly['time_idx'] = range(len(df_monthly))
        
        # Linear regression
        X = df_monthly['time_idx'].values.reshape(-1, 1)
        y = df_monthly[value_col].values
        model = LinearRegression()
        model.fit(X, y)
        slope = model.coef_[0]
        
        # Determine direction
        if slope > 0.01 * y.mean():
            trend = 'increasing'
        elif slope < -0.01 * y.mean():
            trend = 'decreasing'
        else:
            trend = 'stable'
        
        growth_rate = (slope / y.mean()) * 100 if y.mean() > 0 else 0
        return {
            'trend_direction': trend,
            'slope': slope,
            'growth_rate_pct': growth_rate
        }
    
    @staticmethod
    def top_bottom_performers(df, group_col='product', metric='sales', top_n=5):
        """Get top and bottom performers by metric"""
        if df.empty:
            return {'top': pd.DataFrame(), 'bottom': pd.DataFrame()}
        
        grouped = df.groupby(group_col)[metric].sum().sort_values(ascending=False)
        top = grouped.head(top_n).reset_index()
        bottom = grouped.tail(top_n).reset_index()
        return {'top': top, 'bottom': bottom}
    
    @staticmethod
    def actionable_insights(df, kpis):
        """Generate textual insights for decision making"""
        insights = []
        
        if df.empty:
            return ["No data available for the selected filters."]
        
        # Sales trend
        trend = BusinessInsights.detect_trend(df)
        if trend['trend_direction'] == 'increasing':
            insights.append(f"📈 Sales are showing a strong upward trend ({trend['growth_rate_pct']:.1f}% monthly growth). Consider increasing inventory and marketing spend.")
        elif trend['trend_direction'] == 'decreasing':
            insights.append(f"📉 Sales are declining ({trend['growth_rate_pct']:.1f}% monthly decline). Investigate market conditions and competitor actions.")
        else:
            insights.append("📊 Sales trend is stable. Look for incremental improvement opportunities.")
        
        # Top product
        product_perf = df.groupby('product')['sales'].sum().sort_values(ascending=False)
        if not product_perf.empty:
            top_product = product_perf.index[0]
            insights.append(f"🏆 Top performer: {top_product}. Allocate more resources to this product line.")
            if len(product_perf) > 1:
                bottom_product = product_perf.index[-1]
                insights.append(f"⚠️ Underperformer: {bottom_product}. Consider a promotion or redesign.")
        
        # Profit margin
        margin = kpis['profit_margin']
        if margin < 15:
            insights.append(f"💰 Profit margin is low ({margin:.1f}%). Review pricing and cost structure.")
        elif margin > 30:
            insights.append(f"💎 Excellent profit margin ({margin:.1f}%). Explore expansion opportunities.")
        
        # Regional insight
        region_perf = df.groupby('region')['sales'].sum()
        if not region_perf.empty and len(region_perf) > 1:
            best_region = region_perf.idxmax()
            worst_region = region_perf.idxmin()
            if best_region != worst_region:
                insights.append(f"🌍 Best region: {best_region}. Worst region: {worst_region}. Replicate successful tactics from {best_region}.")
        
        return insights