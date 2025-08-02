import streamlit as st
import joblib
import numpy as np

# Load the trained model
model = joblib.load("insurance_model.pkl")

st.set_page_config(page_title="Insurance Charge Predictor", page_icon="💰")
st.title("🏥 Insurance Charges Predictor")

# Input fields
age = st.number_input("Age", min_value=18, max_value=100, value=30)
bmi = st.number_input("BMI", min_value=10.0, max_value=60.0, value=25.0)
children = st.number_input("Number of Children", min_value=0, max_value=10, value=1)
sex = st.selectbox("Sex", ['male', 'female'])
smoker = st.selectbox("Smoker", ['yes', 'no'])
region = st.selectbox("Region", ['northeast', 'northwest', 'southeast', 'southwest'])



# Derived features
is_female = 1 if sex == 'female' else 0
is_smoker = 1 if smoker == 'yes' else 0

region_northwest = 1 if region == 'northwest' else 0
region_southeast = 1 if region == 'southeast' else 0
region_southwest = 1 if region == 'southwest' else 0

# BMI category
bmi_category_Normal = 0
bmi_category_Overweight = 0
bmi_category_Obese = 0

if bmi < 18.5:
    pass
elif 18.5 <= bmi < 25:
    bmi_category_Normal = 1
elif 25 <= bmi < 30:
    bmi_category_Overweight = 1
else:
    bmi_category_Obese = 1

# Final feature array
features = np.array([[
    age,
    is_female,
    bmi,
    children,
    is_smoker,
    region_northwest,
    region_southeast,
    region_southwest,
    bmi_category_Normal,
    bmi_category_Overweight,
    bmi_category_Obese,
    
]])

if st.button("Predict Charges"):
    prediction = model.predict(features)[0]
    st.success(f"💵 Estimated Insurance Charges: {prediction:,.2f}")
