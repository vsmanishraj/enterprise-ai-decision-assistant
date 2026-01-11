
import streamlit as st
import pandas as pd
import plotly.express as px
import requests
import json
import os

# Configuration
API_URL = os.getenv("API_URL", "http://localhost:5000")

st.set_page_config(
    page_title="Enterprise AI Decision Assistant",
    page_icon="📊",
    layout="wide"
)

# Custom CSS for styling
st.markdown("""
<style>
    .main {
        background-color: #f5f5f5;
    }
    .stButton>button {
        width: 100%;
    }
</style>
""", unsafe_allow_html=True)

st.title("📊 Enterprise AI Decision Assistant")
st.markdown("### Intelligent Sales Forecasting & Explanation")

# Sidebar for Inputs
st.sidebar.header("Scenario Simulation")

with st.sidebar.form("prediction_form"):
    region = st.selectbox("Region", ['North America', 'Europe', 'Asia Pacific', 'Latin America', 'MEA'])
    sector = st.selectbox("Sector", ['Technology', 'Finance', 'Healthcare', 'Retail', 'Manufacturing'])
    
    employee_count = st.slider("Employee Count", 50, 5000, 1000)
    ad_spend = st.number_input("Ad Spend ($)", min_value=1000.0, max_value=200000.0, value=10000.0)
    seasonality = st.slider("Seasonality Index", 0.8, 1.2, 1.0, 0.01)
    prev_sales = st.number_input("Previous Sales ($)", min_value=10000.0, max_value=1000000.0, value=100000.0)
    
    submit_button = st.form_submit_button("Predict & Explain")

# Main Dashboard Area
col1, col2 = st.columns([2, 1])

if submit_button:
    # Prepare payload
    payload = {
        "Region": region,
        "Sector": sector,
        "EmployeeCount": employee_count,
        "AdSpend": ad_spend,
        "SeasonalityIndex": seasonality,
        "PreviousSales": prev_sales
    }
    
    try:
        # Call Prediction API
        pred_response = requests.post(f"{API_URL}/predict", json=payload)
        
        if pred_response.status_code == 200:
            prediction = pred_response.json().get("prediction")
            
            with col1:
                st.success("Analysis Complete")
                st.metric(label="Forecasted Sales Revenue", value=f"${prediction:,.2f}")
                
                # Visualization of Input vs Forecast
                chart_data = pd.DataFrame({
                    "Metric": ["Previous Sales", "Forecasted Sales"],
                    "Value": [prev_sales, prediction]
                })
                fig = px.bar(chart_data, x="Metric", y="Value", color="Metric", title="Sales Comparison")
                st.plotly_chart(fig, use_container_width=True)
            
            with col2:
                st.info("Generating Business Explanation...")
                # Call Explain API
                explain_payload = {
                    "features": payload,
                    "prediction": prediction
                }
                explain_response = requests.post(f"{API_URL}/explain", json=explain_payload)
                
                if explain_response.status_code == 200:
                    explanation = explain_response.json().get("explanation")
                    st.markdown("#### 💡 AI Insight")
                    st.write(explanation)
                else:
                    st.error("Failed to fetch explanation.")
        else:
            st.error(f"Prediction Service Unavailable: {pred_response.text}")
            
    except Exception as e:
        st.error(f"Connection Error: {e}")
        st.warning("Ensure the API service is running.")

else:
    st.info("Adjust the parameters in the sidebar and click 'Predict & Explain' to run the analysis.")
    
    # Placeholder visualization
    st.subheader("Historical Context")
    try:
        # Try to load local data for context if available
        data_path = 'data/enterprise_sales.csv'
        if os.path.exists(data_path):
            df = pd.read_csv(data_path)
            # Sample aggregation
            st.write("Aggregated Historical Data by Region")
            hist_fig = px.box(df, x="Region", y="SalesRevenue", color="Region")
            st.plotly_chart(hist_fig, use_container_width=True)
    except Exception:
        st.write("Historical data unavailable for preview.")

