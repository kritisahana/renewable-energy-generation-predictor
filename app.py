import streamlit as st
import pandas as pd
import joblib

# Load model
model = joblib.load("solar_power_model.pkl")

st.title("🔆 Solar Power Generation Predictor")

st.write("Enter weather and time details to estimate power output:")

ambient = st.number_input("Ambient Temperature (°C)", 0.0, 60.0, 30.0)
module = st.number_input("Module Temperature (°C)", 0.0, 80.0, 35.0)
irr = st.number_input("Irradiation (kW/m²)", 0.0, 1.2, 0.8)
hour = st.slider("Hour of Day", 0, 23, 12)
day = st.slider("Day", 1, 31, 15)
month = st.slider("Month", 1, 12, 5)

if st.button("Predict Power Output"):
    pred = model.predict([[ambient, module, irr, hour, day, month]])
    st.success(f"⚡ Predicted AC Power: {pred[0]:.2f} kW")
