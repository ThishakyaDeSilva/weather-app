"""
Page 1: Data Explorer
"""

import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px

def show_data_explorer(df):
    """Display the Data Explorer page"""
    st.markdown("""
    <div class="main-header">
        <h1>📊 Sri Lanka Weather Dataset Explorer</h1>
        <p>Explore the raw weather data with interactive visualizations</p>
    </div>
    """, unsafe_allow_html=True)
    
    if df.empty:
        st.warning("No data available for the selected filters.")
        return
    
    # Key metrics
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        if 'temperature_2m_mean' in df.columns:
            st.metric("🌡️ Avg Temp", f"{df['temperature_2m_mean'].mean():.1f}°C")
    
    with col2:
        if 'precipitation_sum' in df.columns:
            st.metric("🌧️ Total Rain", f"{df['precipitation_sum'].sum():.0f} mm")
    
    with col3:
        if 'windspeed_10m_max' in df.columns:
            st.metric("💨 Wind Speed", f"{df['windspeed_10m_max'].mean():.1f} m/s")
    
    with col4:
        if 'shortwave_radiation_sum' in df.columns:
            st.metric("☀️ Radiation", f"{df['shortwave_radiation_sum'].mean():.0f} MJ/m²")
    
    st.markdown("---")
    
    # Data preview
    st.subheader("📋 Data Preview")
    show_data = st.checkbox("Show Raw Data Table", value=True)
    if show_data:
        st.dataframe(df.head(100), use_container_width=True)
    
    # Interactive visualization
    st.subheader("📈 Interactive Data Visualization")
    
    numeric_cols = df.select_dtypes(include=[np.number]).columns.tolist()
    
    if len(numeric_cols) >= 2:
        col1, col2 = st.columns(2)
        with col1:
            x_var = st.selectbox("X-Axis", numeric_cols)
        with col2:
            y_var = st.selectbox("Y-Axis", numeric_cols, index=1 if len(numeric_cols) > 1 else 0)
        
        fig = px.scatter(df, x=x_var, y=y_var, 
                        color='city' if 'city' in df.columns else None,
                        title=f"{y_var} vs {x_var}",
                        hover_data=['time'] if 'time' in df.columns else None,
                        opacity=0.6)
        st.plotly_chart(fig, use_container_width=True)
    
    # Summary statistics
    st.subheader("📊 Summary Statistics")
    if len(numeric_cols) > 0:
        st.dataframe(df[numeric_cols].describe(), use_container_width=True)