
import streamlit as st
import numpy as np
import joblib

# Load trained model
model = joblib.load("house_price_model.pkl")

# Page configuration
st.set_page_config(
    page_title="House Price Prediction",
    page_icon="🏠"
)

st.title("🏠 House Price Prediction")
st.write("Enter property details to predict the house price.")

# User inputs
medinc = st.number_input("Median Income", min_value=0.0, value=5.0)

houseage = st.number_input("House Age", min_value=0.0, value=20.0)

averooms = st.number_input("Average Rooms", min_value=0.0, value=5.0)

avebedrms = st.number_input("Average Bedrooms", min_value=0.0, value=1.0)

population = st.number_input("Population", min_value=0.0, value=1000.0)

aveoccup = st.number_input("Average Occupancy", min_value=0.0, value=3.0)

latitude = st.number_input("Latitude", value=36.0)

longitude = st.number_input("Longitude", value=-119.0)

# Prediction button
if st.button("Predict House Price"):

    input_data = np.array([[
        medinc,
        houseage,
        averooms,
        avebedrms,
        population,
        aveoccup,
        latitude,
        longitude
    ]])

    prediction = model.predict(input_data)

    price = prediction[0] * 100000

    st.success(
        f"Predicted House Price: ${price:,.2f}"
    )
