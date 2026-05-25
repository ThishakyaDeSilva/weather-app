import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score

def show_rain_prediction(df, selected_city):
    st.markdown("""
    <div class="main-header">
        <h1>🌧️ Rain Prediction Model</h1>
        <p>Group Project: Random Forest Classifier (with 7-Day Rain Lag)</p>
    </div>
    """, unsafe_allow_html=True)
    
    if df.empty:
        st.warning("No data available for the selected filters.")
        return
    
    # 1. Define base current-day features
    base_features = ['temperature_2m_mean', 'temperature_2m_max', 'windspeed_10m_max']
    available_features = [f for f in base_features if f in df.columns]
    
    if 'precipitation_sum' not in df.columns:
        st.error("Target variable 'precipitation_sum' is missing from the dataset.")
        return

    if len(available_features) < 1:
        st.error("Insufficient features for classification.")
        return
    
    # 2. Generate the 7-day lag features ONLY for precipitation
    df_lags = df.copy()
    rain_lag_features = []
    
    for i in range(1, 8):
        lag_col_name = f'rain_lag_{i}'
        df_lags[lag_col_name] = df_lags['precipitation_sum'].shift(i)
        rain_lag_features.append(lag_col_name)
            
    # 3. Prepare Data (Drop rows with NaN values created by shifting)
    cols_to_keep = available_features + rain_lag_features + ['precipitation_sum']
    df_model = df_lags[cols_to_keep].dropna()
    
    # X contains today's weather + the last 7 days of rain
    X = df_model[available_features + rain_lag_features]
    y = (df_model['precipitation_sum'] > 0).astype(int)
    
    # 4. Train Model
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
    
    with st.spinner("Training Random Forest Model..."):
        rf_model = RandomForestClassifier(n_estimators=100, random_state=42, max_depth=10)
        rf_model.fit(X_train, y_train)
        y_pred = rf_model.predict(X_test)
        accuracy = accuracy_score(y_test, y_pred)
    
    # 5. Display Metrics
    col1, col2 = st.columns(2)
    with col1:
        st.metric("Model Accuracy", f"{accuracy:.2%}")
    with col2:
        st.metric("Training Samples", len(X_train))
    
    st.markdown("---")
    
    # 6. Feature Importance Chart
    st.subheader("📊 Feature Importance")
    all_features = available_features + rain_lag_features
    importance_df = pd.DataFrame({
        'Feature': all_features,
        'Importance': rf_model.feature_importances_
    }).sort_values('Importance', ascending=True)
    
    fig = px.bar(importance_df, x='Importance', y='Feature', orientation='h',
                title="What influences today's rain the most?",
                color='Importance', color_continuous_scale='Blues')
    st.plotly_chart(fig, use_container_width=True)
    
    st.markdown("""
    <div class="info-box">
        <strong>📊 Model Interpretation:</strong><br>
        • The model predicts today's rain using today's temperature/wind PLUS the previous 7 days of rainfall.<br>
        • 'rain_lag_1' is yesterday's rainfall amount (mm).<br>
        • Feature importance highlights if recent rain is a stronger predictor than current temperature.
    </div>
    """, unsafe_allow_html=True)

    st.markdown("---")
    
    # 7. Interactive Predictor
    st.subheader("🔮 Interactive Rain Predictor")
    st.write("Adjust today's weather and yesterday's rain. The model will use the dataset's baseline for the remaining 6 days of historical rain.")

    # Grab the very last row of our valid data to act as the baseline history
    latest_data = df_model.iloc[-1:].copy()

    col_input1, col_input2, col_input3, col_input4 = st.columns(4)
    
    # Default values based on the dataset's means and recent history
    def_t_mean = float(df['temperature_2m_mean'].mean()) if 'temperature_2m_mean' in df.columns else 20.0
    def_t_max = float(df['temperature_2m_max'].mean()) if 'temperature_2m_max' in df.columns else 25.0
    def_w_max = float(df['windspeed_10m_max'].mean()) if 'windspeed_10m_max' in df.columns else 15.0
    def_rain_yest = float(latest_data['rain_lag_1'].iloc[0]) if 'rain_lag_1' in latest_data.columns else 0.0

    with col_input1:
        user_t_mean = st.number_input("Today's Mean Temp (°C)", value=round(def_t_mean, 1))
    with col_input2:
        user_t_max = st.number_input("Today's Max Temp (°C)", value=round(def_t_max, 1))
    with col_input3:
        user_w_max = st.number_input("Today's Wind Speed", value=round(def_w_max, 1))
    with col_input4:
        user_rain_yest = st.number_input("Yesterday's Rain (mm)", value=round(def_rain_yest, 1), min_value=0.0)

    if st.button("Predict Rain", type="primary"):
        # Update our baseline row with the user's explicit inputs
        if 'temperature_2m_mean' in latest_data.columns:
            latest_data['temperature_2m_mean'] = user_t_mean
        if 'temperature_2m_max' in latest_data.columns:
            latest_data['temperature_2m_max'] = user_t_max
        if 'windspeed_10m_max' in latest_data.columns:
            latest_data['windspeed_10m_max'] = user_w_max
        latest_data['rain_lag_1'] = user_rain_yest
        
        # Ensure the columns match exactly what the model was trained on
        model_input = latest_data[all_features]
        
        prediction = rf_model.predict(model_input)[0]
        probability = rf_model.predict_proba(model_input)[0] 
        rain_prob = probability[1]
        
        st.markdown("### Prediction Result:")
        if prediction == 1:
            st.error(f"🌧️ **Rain is predicted!**")
            st.info(f"The model is **{rain_prob:.1%}** confident that precipitation will occur today.")
        else:
            st.success(f"☀️ **No rain expected.**")
            st.info(f"The model believes there is only a **{rain_prob:.1%}** chance of rain today.")

    st.markdown("---")
    with st.expander("⚠️ Model Assumptions & Limitations"):
        st.markdown("""
        * **Assumption - Historical Precedence:** The model assumes that future weather patterns will roughly mimic past patterns (using the 7-day lag).
        * **Limitation - Class Imbalance:** If the dataset has significantly more dry days than rainy days, the model might be biased toward predicting "No Rain".
        * **Limitation - Spatial Context:** The model evaluates cities in isolation and doesn't consider storm fronts moving from one city to another.
        """)