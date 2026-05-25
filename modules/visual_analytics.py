"""
Page 4: Visual Analytics
"""

import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px

def show_visual_analytics(df):
    """Display the Visual Analytics page"""
    st.markdown("""
    <div class="main-header">
        <h1>📈 Interactive Visual Analytics</h1>
        <p>Create custom visualizations with interactive controls</p>
    </div>
    """, unsafe_allow_html=True)
    
    if df.empty:
        st.warning("No data available for the selected filters.")
        return
    
    # Visualization type selector with unique key
    viz_type = st.selectbox("Select Visualization Type", 
                            ["Scatter Plot", "Line Chart", "Histogram", "Box Plot", "Correlation Heatmap"],
                            key="visual_analytics_viz_type")
    
    numeric_cols = df.select_dtypes(include=[np.number]).columns.tolist()
    
    if viz_type == "Scatter Plot":
        col1, col2 = st.columns(2)
        with col1:
            x_var = st.selectbox("X-Axis", numeric_cols, key="visual_analytics_scatter_x")
        with col2:
            y_var = st.selectbox("Y-Axis", numeric_cols, 
                               index=1 if len(numeric_cols) > 1 else 0, 
                               key="visual_analytics_scatter_y")
        
        categorical_cols = [c for c in df.columns if c not in numeric_cols]
        color_by = st.selectbox("Color By", ['None'] + categorical_cols, 
                               key="visual_analytics_scatter_color")
        
        fig = px.scatter(df, x=x_var, y=y_var, 
                        color=None if color_by == 'None' else color_by,
                        title=f"{y_var} vs {x_var}",
                        hover_data=['time'] if 'time' in df.columns else None,
                        opacity=0.6,
                        color_discrete_sequence=px.colors.qualitative.Set2)
        
        fig.update_layout(
            plot_bgcolor='rgba(0,0,0,0)',
            paper_bgcolor='rgba(0,0,0,0)',
            font=dict(size=12),
            title_font_size=16,
            hovermode='closest'
        )
        st.plotly_chart(fig, use_container_width=True)
    
    elif viz_type == "Line Chart":
        if 'time' in df.columns:
            y_var = st.selectbox("Y-Axis", numeric_cols, key="visual_analytics_line_y")
            fig = px.line(df, x='time', y=y_var, 
                        title=f"{y_var} over Time",
                        color_discrete_sequence=['#667eea'])
            
            fig.update_layout(
                plot_bgcolor='rgba(0,0,0,0)',
                paper_bgcolor='rgba(0,0,0,0)',
                font=dict(size=12),
                title_font_size=16,
                hovermode='x unified'
            )
            st.plotly_chart(fig, use_container_width=True)
        else:
            st.warning("Time column not available.")
    
    elif viz_type == "Histogram":
        hist_var = st.selectbox("Variable", numeric_cols, key="visual_analytics_hist_var")
        bins = st.slider("Number of bins", 10, 100, 50, key="visual_analytics_hist_bins")
        fig = px.histogram(df, x=hist_var, nbins=bins,
                          title=f"Distribution of {hist_var}",
                          color_discrete_sequence=['#667eea'])
        
        fig.update_layout(
            plot_bgcolor='rgba(0,0,0,0)',
            paper_bgcolor='rgba(0,0,0,0)',
            font=dict(size=12),
            title_font_size=16
        )
        st.plotly_chart(fig, use_container_width=True)
    
    elif viz_type == "Box Plot":
        box_var = st.selectbox("Variable", numeric_cols, key="visual_analytics_box_var")
        categorical_cols = [c for c in df.columns if c not in numeric_cols and c != 'time']
        if categorical_cols:
            group_by = st.selectbox("Group By", categorical_cols, key="visual_analytics_box_group")
            fig = px.box(df, x=group_by, y=box_var,
                        title=f"{box_var} by {group_by}",
                        color=group_by,
                        color_discrete_sequence=px.colors.qualitative.Set2)
            
            fig.update_layout(
                plot_bgcolor='rgba(0,0,0,0)',
                paper_bgcolor='rgba(0,0,0,0)',
                font=dict(size=12),
                title_font_size=16
            )
            st.plotly_chart(fig, use_container_width=True)
        else:
            st.warning("No categorical columns available.")
    
    elif viz_type == "Correlation Heatmap":
        if len(numeric_cols) > 1:
            corr_matrix = df[numeric_cols].corr()
            fig = px.imshow(corr_matrix, text_auto=True, aspect="auto",
                           title="Correlation Heatmap",
                           color_continuous_scale='RdBu_r',
                           zmin=-1, zmax=1)
            
            fig.update_layout(
                font=dict(size=12),
                title_font_size=16
            )
            st.plotly_chart(fig, use_container_width=True)
        else:
            st.warning("Need at least 2 numeric columns.")