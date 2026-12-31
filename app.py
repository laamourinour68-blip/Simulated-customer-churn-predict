#Monthly --> 0 Quarterly --> 1 Annual --> 2
#Churn 0 is No 1 is Yes
#Scaler is exported as scaler.pkl
#Model is exported as model.pkl
#Order of the X -> 'tenure_months', 'monthly_charge', 'tickets', 'contract'

import streamlit as st
import joblib
import numpy as np

scaler=joblib.load("scaler.pkl")
model=joblib.load("model.pkl")

st.title("Churn Prediction App")

st.divider()

st.write("Please enter the values.")

st.divider()

tenure = st.text_input("Enter tenure months")

monthly_charge = st.text_input("Enter monthly charge")

tickets = st.text_input("Enter tickets number")

contract=st.selectbox("Enter the type of contract",["Monthly","Quarterly","Annual"])

st.divider()

predictbutton = st.button("Predict")
if predictbutton:
    if not(tenure!=""):
        st.error("tenure months is missing")
    elif not(tenure.isnumeric()):
        st.error("tenure months is not in a numeric form ")
    if not(monthly_charge!=""):
        st.error("Monthly charge is missing ")
    elif not(monthly_charge.isnumeric()):
        st.error("Monthly charge is not in a numeric form ")
    if not(tickets!=""):
        st.error("Number of tickets is missing ")
    elif not(tickets.isnumeric()):
        st.error("Number of tickets is not in a numeric form ")
    if tenure.isnumeric() and monthly_charge.isnumeric() and tickets.isnumeric():
        contract_selected = 0 if contract =="Monthly" else 1 if contract =="Quarterly" else 2
        X = [int(tenure),int(monthly_charge),int(tickets),contract_selected]
        X1=np.array(X)
        X_array=scaler.transform([X1])
        prediction = model.predict(X_array)[0]
        predicted="Yes" if prediction == 1 else "No"
        st.write(f"Predicted : {predicted}")
else:
    st.error("Please enter the values and use the button")