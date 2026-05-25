"""
Page: Climate Change Signals
"""

import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots

def show_climate_change(df):
    """Display the Climate Change Signals page"""
    st.markdown("""
    <div class="main-header">
        <h1>🌍 Climate Change Signals</h1>
        <p>Analyzing long-term climate trends and patterns</p>
    </div>
    """, unsafe_allow_html=True)
    
    if df.empty:
        st.warning("No data available for the selected filters.")
        return
    
    # Add year column if time exists
    if 'time' in df.columns:
        df['year'] = pd.to_datetime(df['time']).dt.year
        df['month'] = pd.to_datetime(df['time']).dt.month
    
    # Temperature trends
    st.markdown("### 🌡️ Temperature Trends Over Time")
    
    if 'temperature_2m_mean' in df.columns and 'time' in df.columns:
        # Yearly average temperature
        yearly_temp = df.groupby('year')['temperature_2m_mean'].mean().reset_index()
        
        fig = px.line(yearly_temp, x='year', y='temperature_2m_mean',
                     title="Average Temperature by Year",
                     labels={'temperature_2m_mean': 'Temperature (°C)', 'year': 'Year'},
                     markers=True,
                     color_discrete_sequence=['#667eea'])
        
        # Add trend line
        z = np.polyfit(yearly_temp['year'], yearly_temp['temperature_2m_mean'], 1)
        p = np.poly1d(z)
        fig.add_scatter(x=yearly_temp['year'], y=p(yearly_temp['year']),
                       mode='lines', name='Trend',
                       line=dict(dash='dash', color='red'))
        
        fig.update_layout(
            plot_bgcolor='rgba(0,0,0,0)',
            paper_bgcolor='rgba(0,0,0,0)',
            hovermode='x unified'
        )
        st.plotly_chart(fig, use_container_width=True)
        
        # Temperature change indicator
        if len(yearly_temp) > 1:
            temp_change = yearly_temp['temperature_2m_mean'].iloc[-1] - yearly_temp['temperature_2m_mean'].iloc[0]
            col1, col2, col3 = st.columns(3)
            with col1:
                st.metric("📈 Temperature Change", 
                         f"{temp_change:+.2f}°C",
                         delta=f"Over {len(yearly_temp)} years")
            with col2:
                st.metric("🔥 Highest Year", 
                         f"{yearly_temp.loc[yearly_temp['temperature_2m_mean'].idxmax(), 'year']:.0f}",
                         delta=f"{yearly_temp['temperature_2m_mean'].max():.1f}°C")
            with col3:
                st.metric("❄️ Lowest Year", 
                         f"{yearly_temp.loc[yearly_temp['temperature_2m_mean'].idxmin(), 'year']:.0f}",
                         delta=f"{yearly_temp['temperature_2m_mean'].min():.1f}°C")
    
    st.markdown("---")
    
    # Precipitation patterns
    st.markdown("### 🌧️ Precipitation Patterns")
    
    if 'precipitation_sum' in df.columns and 'year' in df.columns:
        yearly_precip = df.groupby('year')['precipitation_sum'].sum().reset_index()
        
        fig = go.Figure()
        fig.add_trace(go.Bar(x=yearly_precip['year'], 
                            y=yearly_precip['precipitation_sum'],
                            name='Annual Precipitation',
                            marker_color='#667eea'))
        
        fig.update_layout(
            title="Annual Precipitation",
            xaxis_title="Year",
            yaxis_title="Precipitation (mm)",
            plot_bgcolor='rgba(0,0,0,0)',
            paper_bgcolor='rgba(0,0,0,0)',
            hovermode='x'
        )
        st.plotly_chart(fig, use_container_width=True)
    
    st.markdown("---")
    
    # Monthly patterns
    st.markdown("### 📅 Seasonal Patterns")
    
    if 'month' in df.columns and 'temperature_2m_mean' in df.columns:
        monthly_avg = df.groupby('month').agg({
            'temperature_2m_mean': 'mean',
            'precipitation_sum': 'sum' if 'precipitation_sum' in df.columns else 'mean'
        }).reset_index()
        
        month_names = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 
                      'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec']
        monthly_avg['month_name'] = monthly_avg['month'].apply(lambda x: month_names[int(x)-1])
        
        # Create figure with secondary y-axis using make_subplots
        fig = make_subplots(specs=[[{"secondary_y": True}]])
        
        # Add precipitation bars
        if 'precipitation_sum' in df.columns:
            fig.add_trace(
                go.Bar(
                    x=monthly_avg['month_name'],
                    y=monthly_avg['precipitation_sum'],
                    name='Precipitation',
                    marker_color='#667eea',
                    opacity=0.7
                ),
                secondary_y=False
            )
        
        # Add temperature line
        fig.add_trace(
            go.Scatter(
                x=monthly_avg['month_name'],
                y=monthly_avg['temperature_2m_mean'],
                name='Temperature',
                line=dict(color='#f44336', width=3),
                mode='lines+markers'
            ),
            secondary_y=True
        )
        
        # Update axes titles
        fig.update_xaxes(title_text="Month")
        fig.update_yaxes(title_text="Precipitation (mm)", secondary_y=False)
        fig.update_yaxes(title_text="Temperature (°C)", secondary_y=True)
        
        # Update layout
        fig.update_layout(
            title_text='Monthly Temperature and Precipitation Patterns',
            plot_bgcolor='rgba(0,0,0,0)',
            paper_bgcolor='rgba(0,0,0,0)',
            hovermode='x unified',
            legend=dict(x=0.1, y=1.1, orientation='h')
        )
        
        st.plotly_chart(fig, use_container_width=True)
    
    # Climate insights
    st.markdown("---")
    st.markdown("""
    <div class="info-box">
        <h4>🔬 Climate Analysis Insights</h4>
        <ul>
            <li><strong>Trend Analysis:</strong> Long-term temperature changes indicate climate patterns</li>
            <li><strong>Precipitation Variability:</strong> Annual rainfall patterns show seasonal monsoon effects</li>
            <li><strong>Seasonal Cycles:</strong> Monthly patterns reveal distinct wet and dry seasons</li>""")