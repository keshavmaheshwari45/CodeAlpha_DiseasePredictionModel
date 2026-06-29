import streamlit as st
from src.predict import predict_disease

st.title("Disease Prediction System")

age = st.number_input("Age")
glucose = st.number_input("Glucose Level")
bp = st.number_input("Blood Pressure")
bmi = st.number_input("BMI")
insulin = st.number_input("Insulin")

if st.button("Predict"):

    data = {
        "Age": age,
        "Glucose": glucose,
        "BloodPressure": bp,
        "BMI": bmi,
        "Insulin": insulin
    }

    result, probability = predict_disease(data)

    st.success(result)
    st.write("Probability:", round(probability,4))