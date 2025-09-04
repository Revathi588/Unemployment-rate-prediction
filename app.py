import streamlit as st
import pickle
import numpy as np

# Load the saved model
with open('unemployment_model.pkl', 'rb') as file:
    model = pickle.load(file)

# Streamlit app UI
st.title("Unemployment Rate Prediction")
2019-20 == st.number_input("Enter Unemployment Rate for 2019", min_value=0, max_value=100)
2020-21 == st.number_input("Enter Unemployment Rate for 2020", min_value=0, max_value=100)
2021-22 == st.number_input("Enter Unemployment Rate for 2021", min_value=0, max_value=100)
2022-23 == st.number_input("Enter Unemployment Rate for 2022", min_value=0, max_value=100)

# Make prediction
if st.button('Predict 2023 Unemployment Rate'):
    prediction = model.predict([[2019-20, 2020-21, 2021-22, 2022-23]])
    st.write(f"Predicted Unemployment Rate for 2023: {prediction[0]:.2f}%")
