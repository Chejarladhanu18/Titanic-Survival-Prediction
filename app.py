import streamlit as st
import joblib

# Load model
model = joblib.load("titanicmodel.pkl")

st.title("🚢 Titanic Survival Prediction")

age = st.number_input("Age", min_value=0)

gender = st.selectbox(
    "Gender",
    ("Male", "Female")
)

if gender == "Male":
    gender = 0
else:
    gender = 1

sib = st.number_input("Siblings / Spouse", min_value=0)

parch = st.number_input("Parents / Children", min_value=0)

fare = st.number_input("Fare", min_value=0.0)

if st.button("Predict"):

    prediction = model.predict([[age, gender, sib, parch, fare]])

    if prediction[0] == 1:
        st.success("✅ Passenger is likely to Survive")
    else:
        st.error("❌ Passenger is unlikely to Survive")