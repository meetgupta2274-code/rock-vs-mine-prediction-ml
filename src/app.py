import streamlit as st
import numpy as np
import pickle

# load trained model
model = pickle.load(open("models/sonar_model.pkl", "rb"))

st.title("Rock vs Mine Prediction using SONAR")

st.write("Enter 60 sonar signal values to predict whether the object is a Rock or a Mine.")

# create input fields
input_data = []

for i in range(60):
    value = st.number_input(f"Feature {i+1}", value=0.0)
    input_data.append(value)

# prediction button
if st.button("Predict"):

    input_array = np.asarray(input_data).reshape(1,-1)

    prediction = model.predict(input_array)

    if prediction[0] == "R":
        st.success("The object is a ROCK")
    else:
        st.error("The object is a MINE")