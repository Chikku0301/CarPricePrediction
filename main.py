# Collecting the input and predicting the price.

import pickle
import streamlit as st
import pandas as pd

year=st.number_input("Enter the manufacturing year ", min_value=19, max_value=2024, value=2000)
age=2024-int(year)
km=st.number_input("Enter KM the car ran : ", min_value=4000, max_value=100000, value=20000)
fuel=st.number_input("Enter the fuel (CNG:0,diesel:1,petrol:2): ", min_value=0, max_value=2)
hp=st.number_input("Enter HP of the car  : ", min_value=60, max_value=200)
weight=st.number_input("Enter weight: ", min_value=1000, max_value=1700)
airbag=st.number_input("Airbag present or not (0,1): ", min_value=0, max_value=1)
centrelock=st.number_input("Central Lock present or not (0,1): ", min_value=0, max_value=1)
parkas=st.number_input("Park assist present or not (0,1): ", min_value=0, max_value=1)
abss=st.number_input("ABS present or not (0,1): ", min_value=0, max_value=1)
auto=st.number_input("Automatic or not (0,1): ", min_value=0, max_value=1)
airco=st.number_input("Air conditioner present or not (0,1): ", min_value=0, max_value=1)
comp=st.number_input("Broadcomputer present or not (0,1): ", min_value=0, max_value=1)
cd=st.number_input("CD player present or not (0,1): ", min_value=0, max_value=1)
wind=st.number_input("Powered windows present or not (0,1): ", min_value=0, max_value=1)
steer=st.number_input("Power steering present or not (0,1): ", min_value=0, max_value=1)
submit_button = st.button("Submit")
t=[age,km,fuel,hp,auto,weight,airbag,centrelock,parkas,abss,airco,comp,cd,wind,steer]
w={v:k for (k,v) in zip(t,['Age_2024','KM','Fuel_Type','HP','Automatic','Weight','Airbag_2','Central_Lock','Parking_Assistant','ABS','Airco', 'Boardcomputer','CD_Player','Powered_Windows', 'Power_Steering'])}
tet=pd.DataFrame(data=w,index=[0])

lm = pickle.load(open('regressor.pkl','rb'))
pre=lm.predict(tet)
if submit_button:
    st.write(f"Predicted price : ${round(float(pre),4)}")