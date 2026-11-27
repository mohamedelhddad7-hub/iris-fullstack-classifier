import os
import requests
import streamlit as st

API_URL = os.getenv("API_URL", "http://api:8000")

st.set_page_config(page_title="Iris Full-Stack Classifier", layout="centered")
st.title("Iris Species Classifier")
st.write("Enter the four flower measurements in centimetres to predict the Iris species.")

with st.form("iris_form"):
    col1, col2 = st.columns(2)
    with col1:
        sepal_length = st.number_input("Sepal Length (cm)", min_value=0.0, max_value=15.0, value=5.1, step=0.1)
        petal_length = st.number_input("Petal Length (cm)", min_value=0.0, max_value=15.0, value=1.4, step=0.1)
    with col2:
        sepal_width = st.number_input("Sepal Width (cm)", min_value=0.0, max_value=15.0, value=3.5, step=0.1)
        petal_width = st.number_input("Petal Width (cm)", min_value=0.0, max_value=15.0, value=0.2, step=0.1)

    submitted = st.form_submit_button("Predict Species")

if submitted:
    payload = {
        "feature_array": [sepal_length, sepal_width, petal_length, petal_width]
    }
    try:
        response = requests.post(f"{API_URL}/predict", json=payload, timeout=10)
        response.raise_for_status()
        result = response.json().get("prediction", {})
        species = result.get("class_name", "Unknown")
        class_id = result.get("class_id ", result.get("class_id", "N/A"))

        st.success(f"Predicted Species: **{species.capitalize()}** (Class ID: {class_id})")
    except requests.exceptions.RequestException as exc:
        st.error(f"Failed to connect to the API at {API_URL}: {exc}")