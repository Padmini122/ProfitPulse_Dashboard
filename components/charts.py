import plotly.express as px
import plotly.graph_objects as go
import streamlit as st

def kpi_card(title, value, delta=None, delta_color='normal', format_type='currency'):
    """Display a KPI card using streamlit metric"""
    if format_type == 'currency':
        formatted_value = f"${value:,.0f}"
    elif format_type == 'percentage':
        formatted_value = f"{value:.1f}%"
    elif format_type == 'number':
        formatted_value = f"{value:,.0f}"
    else:
        formatted_value = str(value)
    
    if delta is not None:
        st.metric(label=title, value=formatted_value, delta=delta, delta_color=delta_color)
    else:
        st.metric(label=title, value=formatted_value)

def line_chart(df, x='date', y='sales', color=None, title='Sales Trend', 
               height=400, show_zoom=True):
    """Create an interactive line chart"""
    if df.empty:
        return go.Figure().add_annotation(text="No data available", showarrow=False)
    
    fig = px.line(df, x=x, y=y, color=color, title=title,
                  labels={x: 'Date', y: 'Sales ($)', color: 'Legend'},
                  template='plotly_white')
    fig.update_layout(height=height, hovermode='x unified')
    if not show_zoom:
        fig.update_xaxes(rangeslider_visible=False)
    else:
        fig.update_xaxes(rangeslider_visible=True, rangeslider_thickness=0.05)
    
    fig.update_traces(line=dict(width=2), mode='lines+markers')
    return fig

def bar_chart(df, x='product', y='sales', color=None, title='Bar Chart', 
              orientation='v', height=400):
    """Create a bar chart"""
    if df.empty:
        return go.Figure().add_annotation(text="No data available", showarrow=False)
    
    if orientation == 'h':
        fig = px.bar(df, y=x, x=y, color=color, title=title,
                     labels={x: '', y: 'Sales ($)', color: 'Legend'},
                     template='plotly_white', orientation='h')
    else:
        fig = px.bar(df, x=x, y=y, color=color, title=title,
                     labels={x: '', y: 'Sales ($)', color: 'Legend'},
                     template='plotly_white')
    fig.update_layout(height=height)
    return fig

def treemap(df, path=['region', 'product'], values='sales', title='Sales Treemap',
            height=450):
    """Create a treemap for hierarchical data"""
    if df.empty:
        return go.Figure().add_annotation(text="No data available", showarrow=False)
    
    # Aggregate data for treemap
    aggregated = df.groupby(path).agg({values: 'sum'}).reset_index()
    
    fig = px.treemap(aggregated, path=path, values=values, title=title,
                     color=values, color_continuous_scale='Blues',
                     template='plotly_white')
    fig.update_layout(height=height)
    fig.update_traces(textinfo="label+value+percent root", hovertemplate='<b>%{label}</b><br>Sales: $%{value:,.0f}<br>%{percentRoot:.1%} of total')
    return fig

def export_button(df, filename='filtered_data.csv', button_label='📥 Export to CSV'):
    """Provide a button to export dataframe to CSV"""
    csv = df.to_csv(index=False).encode('utf-8')
    st.download_button(
        label=button_label,
        data=csv,
        file_name=filename,
        mime='text/csv',
    )