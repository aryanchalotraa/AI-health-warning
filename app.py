import streamlit as st
from api import get_city_data
from ml_forecast import predict_respiratory_risk
from disease_logic import predict_disease_risk

st.title("🌍 AI Environmental Disease Prediction System")

city = st.selectbox("Select City", ["Delhi","Jammu","Mumbai","Shimla","Kolkata"])

if st.button("Analyze"):
    data = get_city_data(city)   # must return same columns as dataset

    predicted_cases = predict_respiratory_risk(data)

    result = predict_disease_risk(
    predicted_cases,
    data["population_density"],
    data["AQI"]
)


    st.metric("Predicted Respiratory Admissions", int(predicted_cases))
    st.metric("Health Risk Index (HRI)", result["hri"])

    st.subheader("Risk Level")
    st.write(result["risk_level"])

    st.subheader("Likely Diseases")
    for d in result["predicted_diseases"]:
        st.write("•", d)
