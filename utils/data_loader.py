"""
Data loading and preprocessing functions
"""

import pandas as pd
import numpy as np
import streamlit as st

@st.cache_data
def load_data():
    """Load and preprocess the weather dataset with lag features"""
    try:
        df = pd.read_csv("SriLanka_Weather_Dataset_V1.csv")
        
        # Convert time to datetime
        if 'time' in df.columns:
            df['time'] = pd.to_datetime(df['time'])
        
        # Create binary rain target
        if 'precipitation_sum' in df.columns:
            df['rain_today'] = (df['precipitation_sum'] > 0).astype(int)
            df['rain_tomorrow'] = (df['precipitation_sum'].shift(-1) > 0).astype(int)
        
        # Add lag features (1-7 days)
        # Precipitation lags
        for lag in range(1, 8):
            if 'precipitation_sum' in df.columns:
                df[f'precip_lag_{lag}'] = df['precipitation_sum'].shift(lag)
        
        # Temperature lags
        for lag in range(1, 8):
            if 'temperature_2m_mean' in df.columns:
                df[f'temp_lag_{lag}'] = df['temperature_2m_mean'].shift(lag)
        
        # Wind speed lags
        for lag in range(1, 8):
            if 'windspeed_10m_max' in df.columns:
                df[f'wind_lag_{lag}'] = df['windspeed_10m_max'].shift(lag)
        
        # Radiation lags
        for lag in range(1, 8):
            if 'shortwave_radiation_sum' in df.columns:
                df[f'radiation_lag_{lag}'] = df['shortwave_radiation_sum'].shift(lag)
        
        # Rolling statistics (7-day window)
        if 'precipitation_sum' in df.columns:
            df['precip_rolling_mean_7'] = df['precipitation_sum'].rolling(window=7).mean()
            df['precip_rolling_std_7'] = df['precipitation_sum'].rolling(window=7).std()
        
        if 'temperature_2m_mean' in df.columns:
            df['temp_rolling_mean_7'] = df['temperature_2m_mean'].rolling(window=7).mean()
        
        # Drop rows with NaN values
        df = df.dropna().reset_index(drop=True)
        
        return df
    except FileNotFoundError:
        st.error("❌ Dataset not found. Please ensure 'SriLanka_Weather_Dataset_V1.csv' is in the same directory.")
        return pd.DataFrame()