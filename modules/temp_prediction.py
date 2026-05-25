import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go
from sklearn.linear_model import LinearRegression
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_squared_error, r2_score

def show_temp_prediction(df, selected_city):
    """Display the Temperature Prediction page"""
    st.markdown("""
    <div class="main-header">
        <h1>🌡️ Maximum Temperature Prediction</h1>
        <p>Individual Contribution: Multiple Linear Regression Model</p>
    </div>
    """, unsafe_allow_html=True)
    
    if df.empty:
        st.warning("No data available for the selected filters.")
        return
    
    # ADDED: 'precipitation_hours' to the feature list
    reg_features = [
        'temperature_2m_mean', 
        'shortwave_radiation_sum', 
        'windspeed_10m_max', 
        'precipitation_hours'
    ]
    target = 'temperature_2m_max'
    
    available_features = [f for f in reg_features if f in df.columns]
    
    if target not in df.columns:
        st.error(f"Target column '{target}' not found.")
        return
    
    # Train model
    model_data = df[available_features + [target]].dropna()
    X = model_data[available_features]
    y = model_data[target]
    
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
    
    with st.spinner("Training Linear Regression Model..."):
        lr_model = LinearRegression()
        lr_model.fit(X_train, y_train)
        y_pred = lr_model.predict(X_test)
        r2 = r2_score(y_test, y_pred)
        rmse = np.sqrt(mean_squared_error(y_test, y_pred))
    
    # Display metrics
    col1, col2, col3 = st.columns(3)
    with col1:
        st.metric("R² Score", f"{r2:.3f}")
    with col2:
        st.metric("RMSE", f"{rmse:.2f}°C")
    with col3:
        st.metric("Training Samples", len(X_train))
    
    st.markdown("---")
    
    # Interactive prediction
    st.subheader("🔮 Predict Maximum Temperature")
    st.write(f"Adjust the values below to predict maximum temperature in **{selected_city}**:")
    
    # ADDED: Clean UI label for precipitation hours
    feature_labels = {
        'temperature_2m_mean': 'Mean Temperature (°C)',
        'shortwave_radiation_sum': 'Solar Radiation (MJ/m²)',
        'windspeed_10m_max': 'Wind Speed (m/s)',
        'precipitation_hours': 'Precipitation Duration (hours)'
    }

    # Dynamically generate sliders and capture inputs
    input_data = {}
    for feature in available_features:
        label = feature_labels.get(feature, feature)
        
        # Handle decimal precision differently for hours vs other metrics
        step_val = 1.0 if feature == 'precipitation_hours' else 0.1
        
        input_data[feature] = st.slider(
            label, 
            min_value=float(X_train[feature].min()), 
            max_value=float(X_train[feature].max()), 
            value=float(X_train[feature].mean()),
            step=step_val
        )
    
    # Create input DataFrame directly from the dictionary
    input_df = pd.DataFrame([input_data])
    prediction = lr_model.predict(input_df)[0]
    
    st.markdown(f"""
    <div class="success-box">
        <h3>📊 Predicted Maximum Temperature</h3>
        <h2>{prediction:.1f}°C</h2>
    </div>
    """, unsafe_allow_html=True)
    
    # Actual vs Predicted plot
    st.subheader("📈 Model Performance: Actual vs Predicted")
    results_df = pd.DataFrame({'Actual': y_test, 'Predicted': y_pred})
    
    fig = px.scatter(results_df, x='Actual', y='Predicted', opacity=0.5,
                     title=f"Actual vs Predicted Max Temperature ({selected_city})")
    
    fig.add_trace(go.Scatter(x=[y_test.min(), y_test.max()], y=[y_test.min(), y_test.max()],
                             mode='lines', name='Perfect Prediction',
                             line=dict(color='red', dash='dash')))
                             
    st.plotly_chart(fig, use_container_width=True)

    st.markdown("---")
    with st.expander("⚠️ Model Assumptions & Limitations"):
        st.markdown("""
        * **Assumption of Linearity:** This model assumes a straight-line relationship between temperature and the predictor variables (like solar radiation).
        * **Limitation - Extreme Events:** Linear regression struggles to predict sudden, extreme weather anomalies (like unexpected heatwaves).
        * **Limitation - Missing Variables:** The model does not account for micro-climates, humidity, or cloud cover, which could improve accuracy.
        """)





