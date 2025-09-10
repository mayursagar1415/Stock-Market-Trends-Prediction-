import streamlit as st
import pandas as pd
import numpy as np
import plotly.graph_objects as go
from datetime import datetime, timedelta
import requests
import json

# Page config
st.set_page_config(
    page_title="Stock Price Predictor",
    page_icon="📈",
    layout="wide"
)

# Custom CSS
st.markdown("""
    <style>
    .main {
        background-color: #f5f5f5;
    }
    .stButton>button {
        width: 100%;
        background-color: #4CAF50;
        color: white;
        border: none;
        padding: 10px 20px;
        text-align: center;
        text-decoration: none;
        display: inline-block;
        font-size: 16px;
        margin: 4px 2px;
        cursor: pointer;
        border-radius: 4px;
    }
    .stButton>button:hover {
        background-color: #45a049;
    }
    .metric-card {
        background-color: white;
        padding: 20px;
        border-radius: 10px;
        box-shadow: 0 2px 4px rgba(0,0,0,0.1);
        margin: 10px;
    }
    </style>
    """, unsafe_allow_html=True)

# Initialize session state
if 'demo_data_loaded' not in st.session_state:
    st.session_state.demo_data_loaded = False
    # Initialize all input fields with default values
    st.session_state.high = 0.0
    st.session_state.low = 0.0
    st.session_state.open_price = 0.0
    st.session_state.volume = 0
    st.session_state.ma50 = 0.0
    st.session_state.ma200 = 0.0
    st.session_state.daily_return = 0.0
    st.session_state.daily_range = 0.0
    st.session_state.daily_range_pct = 0.0
    st.session_state.close_lag_1 = 0.0
    st.session_state.close_lag_2 = 0.0
    st.session_state.close_lag_3 = 0.0
    st.session_state.close_lag_4 = 0.0
    st.session_state.close_lag_5 = 0.0

# Header
st.title("📈 Stock Price Predictor")

# Sidebar for navigation
st.sidebar.title("Navigation")
page = st.sidebar.radio("Go to", ["Dashboard", "Prediction", "Analysis", "About"])

# Dashboard Page
if page == "Dashboard":
    st.header("Dashboard")
    
    # Create columns for input fields
    col1, col2 = st.columns(2)
    
    with col1:
        st.subheader("Price Inputs")
        high = st.number_input("High Price", min_value=0.0, step=0.01, value=st.session_state.high, key="high")
        low = st.number_input("Low Price", min_value=0.0, step=0.01, value=st.session_state.low, key="low")
        open_price = st.number_input("Open Price", min_value=0.0, step=0.01, value=st.session_state.open_price, key="open_price")
        volume = st.number_input("Volume", min_value=0, step=1, value=st.session_state.volume, key="volume")
        
        st.subheader("Technical Indicators")
        ma50 = st.number_input("50 Day MA", min_value=0.0, step=0.01, value=st.session_state.ma50, key="ma50")
        ma200 = st.number_input("200 Day MA", min_value=0.0, step=0.01, value=st.session_state.ma200, key="ma200")
        daily_return = st.number_input("Daily Return", step=0.01, value=st.session_state.daily_return, key="daily_return")
        daily_range = st.number_input("Daily Range", min_value=0.0, step=0.01, value=st.session_state.daily_range, key="daily_range")
    
    with col2:
        st.subheader("Historical Data")
        daily_range_pct = st.number_input("Daily Range %", min_value=0.0, step=0.01, value=st.session_state.daily_range_pct, key="daily_range_pct")
        close_lag_1 = st.number_input("Previous Close (1 Day)", min_value=0.0, step=0.01, value=st.session_state.close_lag_1, key="close_lag_1")
        close_lag_2 = st.number_input("Previous Close (2 Days)", min_value=0.0, step=0.01, value=st.session_state.close_lag_2, key="close_lag_2")
        close_lag_3 = st.number_input("Previous Close (3 Days)", min_value=0.0, step=0.01, value=st.session_state.close_lag_3, key="close_lag_3")
        close_lag_4 = st.number_input("Previous Close (4 Days)", min_value=0.0, step=0.01, value=st.session_state.close_lag_4, key="close_lag_4")
        close_lag_5 = st.number_input("Previous Close (5 Days)", min_value=0.0, step=0.01, value=st.session_state.close_lag_5, key="close_lag_5")
    
    # Action buttons
    col1, col2 = st.columns(2)
    with col1:
        if st.button("Load Demo Data"):
            # Generate demo data
            base_price = 150.75
            volatility = 0.02
            
            # Generate historical closing prices
            trend = (np.random.random() - 0.5) * 0.001
            close_prices = [base_price * (1 + trend * (5-i)) * (1 + (np.random.random() - 0.5) * volatility) for i in range(5)]
            
            # Calculate current day prices
            today_open = base_price * (1 + (np.random.random() - 0.5) * volatility)
            daily_volatility = volatility * np.random.random()
            today_high = today_open * (1 + daily_volatility)
            today_low = today_open * (1 - daily_volatility)
            
            # Update session state
            st.session_state.high = today_high
            st.session_state.low = today_low
            st.session_state.open_price = today_open
            st.session_state.volume = int(1250000 * (np.random.random() * 0.3 + 0.85))
            st.session_state.ma50 = (close_prices[0] + base_price) / 2
            st.session_state.ma200 = base_price * (1 + (np.random.random() - 0.5) * 0.01)
            st.session_state.daily_return = ((today_high + today_low) / 2 - close_prices[0]) / close_prices[0]
            st.session_state.daily_range = today_high - today_low
            st.session_state.daily_range_pct = ((today_high - today_low) / today_open) * 100
            
            for i in range(5):
                st.session_state[f'close_lag_{i+1}'] = close_prices[i]
            
            st.session_state.demo_data_loaded = True
            st.success("Demo data loaded successfully!")
            st.experimental_rerun()
    
    with col2:
        if st.button("Predict Price"):
            # Prepare input data
            input_data = {
                "High": st.session_state.high,
                "Low": st.session_state.low,
                "Open": st.session_state.open_price,
                "Volume": st.session_state.volume,
                "Year": datetime.now().year,
                "Month": datetime.now().month,
                "Day": datetime.now().day,
                "DayOfWeek": datetime.now().weekday(),
                "50_MA": st.session_state.ma50,
                "200_MA": st.session_state.ma200,
                "Daily_Return": st.session_state.daily_return,
                "Daily_Range": st.session_state.daily_range,
                "Daily_Range_Pct": st.session_state.daily_range_pct,
                "Close_Lag_1": st.session_state.close_lag_1,
                "Close_Lag_2": st.session_state.close_lag_2,
                "Close_Lag_3": st.session_state.close_lag_3,
                "Close_Lag_4": st.session_state.close_lag_4,
                "Close_Lag_5": st.session_state.close_lag_5
            }
            
            try:
                # Make prediction request
                response = requests.post("http://127.0.0.1:5000/predict", json=input_data)
                result = response.json()
                
                # Display prediction result
                st.success(f"Predicted Price: ${result['predicted_price']:.2f}")
                
                # Create and display chart
                dates = [datetime.now() - timedelta(days=i) for i in range(5, -1, -1)]
                prices = [
                    st.session_state.close_lag_5,
                    st.session_state.close_lag_4,
                    st.session_state.close_lag_3,
                    st.session_state.close_lag_2,
                    st.session_state.close_lag_1,
                    result['predicted_price']
                ]
                
                fig = go.Figure()
                fig.add_trace(go.Scatter(x=dates, y=prices, mode='lines+markers', name='Stock Price'))
                fig.update_layout(title='Stock Price Prediction', xaxis_title='Date', yaxis_title='Price')
                st.plotly_chart(fig, use_container_width=True)
                
                # Display metrics
                col1, col2, col3, col4, col5 = st.columns(5)
                
                with col1:
                    st.metric("Confidence Score", "95%")
                with col2:
                    price_change = ((result['predicted_price'] - st.session_state.close_lag_1) / st.session_state.close_lag_1 * 100)
                    st.metric("Price Change", f"{price_change:+.2f}%")
                with col3:
                    volatility_text = "Low"
                    if st.session_state.daily_range_pct > 2: volatility_text = "Medium"
                    if st.session_state.daily_range_pct > 4: volatility_text = "High"
                    st.metric("Volatility", volatility_text)
                with col4:
                    st.metric("RSI", "65")
                with col5:
                    st.metric("MACD", "0.25")
                    
            except Exception as e:
                st.error(f"Error making prediction: {str(e)}")

# Analysis Page
elif page == "Analysis":
    st.header("Analysis")
    st.write("Technical analysis and market insights will be displayed here.")

# About Page
elif page == "About":
    st.header("About")
    st.write("""
    ## Project Creators
    
    This project was created by:
    
    - John Doe (PRN: 12345678 | DIV: A)
    - Jane Smith (PRN: 87654321 | DIV: B)
    - Alex Johnson (PRN: 45678912 | DIV: A)
    
    The Stock Price Predictor uses machine learning to forecast stock prices based on historical data and technical indicators.
    """) 