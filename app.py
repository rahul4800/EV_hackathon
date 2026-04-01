import streamlit as st
import pandas as pd
import pickle

# load model

with open("EV_pred.pkl", "rb") as f:
    model = pickle.load(f)

st.title("EV Charging Behavior & Financial Risk Prediction")

st.write("Enter EV details")

# inputs
Age = st.number_input("Age", min_value=0)
City_tier = st.selectbox("City_Tier",[1,2,3,4,5])
Ev_type_kw = st.selectbox("EV_Type", [2,3,4,5])