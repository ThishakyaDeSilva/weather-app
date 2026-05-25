import streamlit as st

def show_insights_report():
    """Display the Insights & Report page"""
    
    # Header
    st.markdown("""
        <div style="text-align: center; padding: 1.5rem 0;">
            <h1 style="font-size: 2.8rem; margin-bottom: 0.5rem;">📝 Climate Insights & Report</h1>
            <p style="font-size: 1.3rem; color: #555; margin: 0;">
                Key findings and actionable recommendations from the analysis
            </p>
        </div>
    """, unsafe_allow_html=True)

    st.divider()

    # Overview
    st.subheader("Overview")
    st.markdown("""
        This comprehensive analysis of **Sri Lanka's weather patterns** reveals significant 
        seasonal and regional variations in precipitation and temperature across the island.
    """)

    # Key Findings
    st.subheader("Key Findings")

    col1, col2 = st.columns(2)

    with col1:
        st.markdown("#### 1. Precipitation Patterns")
        st.markdown("""
        - **Southwest Monsoon (May–September)**: Primary source of heavy rainfall
        - **Wet Zone vs Dry Zone**: Significant disparity in annual rainfall
        - **High variability** observed between seasons
        """)

    with col2:
        st.markdown("#### 2. Temperature Trends")
        st.markdown("""
        - **Peak temperatures** occur in April–May (pre-monsoon period)
        - **Dry Zone** consistently records higher temperatures (28–30°C average)
        - Clear seasonal influence on daily temperature range
        """)

    st.markdown("#### 3. Model Performance")
    st.markdown("""
    - **Rain Prediction (Random Forest)**: Strong performance in predicting rain occurrence
    - **Temperature Prediction (Linear Regression)**: Reliable forecasts using mean temperature, solar radiation, and wind speed
    """)

    st.divider()

    # Recommendations
    st.subheader("Recommendations")

    tab1, tab2, tab3 = st.tabs(["🌾 Agriculture", "🏗️ Infrastructure", "📈 Model Improvement"])

    with tab1:
        st.markdown("""
        **For Agriculture**
        1. Align planting and harvesting schedules with monsoon patterns
        2. Implement efficient water storage and irrigation systems for dry periods
        3. Choose climate-resilient crop varieties for each agro-ecological zone
        """)

    with tab2:
        st.markdown("""
        **For Infrastructure**
        1. Strengthen drainage systems in the Wet Zone to handle intense monsoon rains
        2. Enhance coastal defenses against high winds and storm surges
        3. Design climate-adaptive infrastructure considering regional temperature extremes
        """)

    with tab3:
        st.markdown("""
        **For Model Improvement**
        1. Expand data collection with more weather stations across Sri Lanka
        2. Incorporate additional features: humidity, atmospheric pressure, and soil moisture
        3. Explore advanced models such as **LSTM**, **XGBoost**, and ensemble methods
        """)

    st.divider()

    # Footer
    st.caption("Dashboard powered by Streamlit • Models: Random Forest & Linear Regression")