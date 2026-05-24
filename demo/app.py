import os
import requests
import streamlit as st

API_URL = os.getenv(
    "API_URL",
    "https://housing-api-898914330865.europe-west1.run.app"
).rstrip("/")

st.set_page_config(
    page_title="California Housing Price Predictor",
    page_icon="🏠",
    layout="centered"
)

st.title("🏠 California Housing Price Predictor")

st.write(
    "Enter housing district information and the app will predict the median house value using the deployed ML API."
)

st.markdown("### Input features")

longitude = st.number_input("Longitude", value=-122.23)
latitude = st.number_input("Latitude", value=37.88)
housing_median_age = st.number_input("Housing median age", value=41.0, min_value=0.0)
total_rooms = st.number_input("Total rooms", value=880.0, min_value=0.0)
total_bedrooms = st.number_input("Total bedrooms", value=129.0, min_value=0.0)
population = st.number_input("Population", value=322.0, min_value=0.0)
households = st.number_input("Households", value=126.0, min_value=0.0)
median_income = st.number_input("Median income", value=8.3252, min_value=0.0)

ocean_proximity = st.selectbox(
    "Ocean proximity",
    ["NEAR BAY", "<1H OCEAN", "INLAND", "NEAR OCEAN", "ISLAND"]
)

if st.button("Predict house value"):
    payload = [
        {
            "longitude": longitude,
            "latitude": latitude,
            "housing_median_age": housing_median_age,
            "total_rooms": total_rooms,
            "total_bedrooms": total_bedrooms,
            "population": population,
            "households": households,
            "median_income": median_income,
            "ocean_proximity": ocean_proximity
        }
    ]

    try:
        response = requests.post(f"{API_URL}/predict/", json=payload, timeout=30)
        response.raise_for_status()
        result = response.json()[0]

        predicted_value = result["predicted_median_house_value"]
        unit = result.get("unit", "USD")

        st.success(f"Predicted median house value: {predicted_value:,.2f} {unit}")

        with st.expander("Show raw API response"):
            st.json(result)

    except Exception as e:
        st.error("Prediction failed.")
        st.write(e)

st.markdown("---")
st.caption("Model served by FastAPI on Google Cloud Run. Demo built with Streamlit.")
