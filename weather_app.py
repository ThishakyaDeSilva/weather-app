"""
Enhanced Sri Lanka Weather Data Explorer
Main application with top navigation
Some random text
"""

import streamlit as st
import sys
import os

# Add the current directory to path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

# Page configuration MUST be the first Streamlit command
st.set_page_config(
    page_title="Sri Lanka Weather Explorer",
    page_icon="🌦️",
    layout="wide",
    initial_sidebar_state="expanded"
)

from utils.data_loader import load_data
from utils.visualizations import apply_custom_css

# Import all page modules
from modules.data_explorer import show_data_explorer
from modules.rain_prediction import show_rain_prediction
from modules.temp_prediction import show_temp_prediction
from modules.visual_analytics import show_visual_analytics
from modules.climate_change import show_climate_change
from modules.insights_report import show_insights_report

# Apply custom CSS
apply_custom_css()

# Load data
df = load_data()

# ==========================================
# Enhanced Header with Animation
# ==========================================
st.markdown("""
<div style="text-align: center; padding: 2rem; background: linear-gradient(135deg, rgba(102, 126, 234, 0.1) 0%, rgba(118, 75, 162, 0.1) 100%); border-radius: 20px; margin-bottom: 1rem;">
    <h1 style="font-size: 3rem; font-weight: 800; background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); -webkit-background-clip: text; -webkit-text-fill-color: transparent; margin: 0;">
        🌤️ Sri Lanka Weather Explorer
    </h1>
    <p style="font-size: 1.2rem; color: #666; margin-top: 0.5rem;">
        Advanced Climate Data Analytics & Prediction Platform
    </p>
</div>
""", unsafe_allow_html=True)

# ==========================================
# Sidebar Filters with Enhanced Styling
# ==========================================
st.sidebar.markdown("""
<div style="text-align: center; padding: 1rem; margin-bottom: 1rem;">
    <h2 style="color: white; margin: 0;">🔍 Filters</h2>
</div>
""", unsafe_allow_html=True)

# City filter with "All Cities" option
if not df.empty and 'city' in df.columns:
    # Get unique cities and add "All Cities" option at the beginning
    cities = ['All Cities'] + sorted(df['city'].unique().tolist())
    selected_city = st.sidebar.selectbox("🏙️ Select City", cities)
    
    # Filter data based on selection
    if selected_city == "All Cities":
        df_filtered = df.copy()
    else:
        df_filtered = df[df['city'] == selected_city].copy()
else:
    df_filtered = df.copy()
    selected_city = "All Cities"

# Date range filter
if not df_filtered.empty and 'time' in df_filtered.columns:
    min_date = df_filtered['time'].min().date()
    max_date = df_filtered['time'].max().date()
    date_range = st.sidebar.date_input(
        "📅 Date Range",
        [min_date, max_date],
        min_value=min_date,
        max_value=max_date
    )
    if len(date_range) == 2:
        start_date, end_date = date_range
        df_filtered = df_filtered[
            (df_filtered['time'].dt.date >= start_date) & 
            (df_filtered['time'].dt.date <= end_date)
        ]

# Display dataset stats with cards
st.sidebar.markdown("---")
st.sidebar.markdown("""
<div style="background: rgba(255,255,255,0.1); padding: 1rem; border-radius: 10px; margin: 1rem 0;">
    <h3 style="color: white; margin: 0 0 1rem 0;">📊 Dataset Stats</h3>
</div>
""", unsafe_allow_html=True)

st.sidebar.markdown(f"""
<div style="background: rgba(255,255,255,0.15); padding: 0.75rem; border-radius: 8px; margin: 0.5rem 0;">
    <strong>Records:</strong> {len(df_filtered):,}
</div>
""", unsafe_allow_html=True)

st.sidebar.markdown(f"""
<div style="background: rgba(255,255,255,0.15); padding: 0.75rem; border-radius: 8px; margin: 0.5rem 0;">
    <strong>City:</strong> {selected_city}
</div>
""", unsafe_allow_html=True)

if not df_filtered.empty and 'time' in df_filtered.columns:
    st.sidebar.markdown(f"""
    <div style="background: rgba(255,255,255,0.15); padding: 0.75rem; border-radius: 8px; margin: 0.5rem 0;">
        <strong>Period:</strong><br>{df_filtered['time'].min().date()} to {df_filtered['time'].max().date()}
    </div>
    """, unsafe_allow_html=True)

# Optional: Add city count if "All Cities" is selected
if selected_city == "All Cities" and 'city' in df.columns:
    st.sidebar.markdown(f"""
    <div style="background: rgba(255,255,255,0.15); padding: 0.75rem; border-radius: 8px; margin: 0.5rem 0;">
        <strong>Cities:</strong> {df_filtered['city'].nunique()}
    </div>
    """, unsafe_allow_html=True)

    
# ==========================================
# Tab Navigation with Icons
# ==========================================
tab1, tab2, tab3, tab4, tab5, tab6 = st.tabs([
    "📊 Data Explorer", 
    "🌧️ Rain Prediction", 
    "🌡️ Temperature", 
    "📈 Visual Analytics",
    "🌍 Climate Change",
    "📝 Insights"
])

with tab1:
    show_data_explorer(df_filtered)

with tab2:
    show_rain_prediction(df_filtered, selected_city)

with tab3:
    show_temp_prediction(df_filtered, selected_city)

with tab4:
    show_visual_analytics(df_filtered)

with tab5:
    show_climate_change(df_filtered)

with tab6:
    show_insights_report()