import streamlit as st
import pickle, json
import pandas as pd
import numpy as np

st.title("Bangalore House Price Predictor")

@st.cache_resource
def load():
    model = pickle.load(open("house_model.pkl", "rb"))
    columns = json.load(open("columns.json"))
    return model, columns

model, columns = load()

locations = sorted([c.replace("location_", "") for c in columns if c.startswith("location_")])

location = st.selectbox("Location", locations)
sqft = st.number_input("Total sqft", min_value=300, max_value=10000, value=1200)
bath = st.number_input("Bathrooms", min_value=1, max_value=10, value=2)
bhk = st.number_input("BHK", min_value=1, max_value=10, value=2)

if st.button("Predict price"):
    x = pd.DataFrame(np.zeros((1, len(columns))), columns=columns)
    x["total_sqft"] = sqft
    x["bath"] = bath
    x["bhk"] = bhk
    x["location_" + location] = 1
    price = model.predict(x)[0]
    st.success(f"Estimated price: ₹{price:.1f} lakh")
