import streamlit as st

st.title("🩺 DiabePredict - Diabetes Prediction")
st.write("Check your Diabetes Risk in 10 seconds!")

age = st.slider("Age", 18, 90, 35)
glucose = st.number_input("Glucose Level", 50, 300, 120)
bp = st.number_input("Blood Pressure", 40, 180, 80)
bmi = st.number_input("BMI", 15.0, 50.0, 25.0)
insulin = st.number_input("Insulin", 0, 300, 100)

if st.button("Predict Now"):
    risk_score = 0
    if glucose > 140:
        risk_score += 2
    if bmi > 30:
        risk_score += 1
    if age > 50:
        risk_score += 1
    if bp > 120:
        risk_score += 1

    if risk_score >= 3:
        st.error("⚠️ High Risk - Please consult doctor")
    elif risk_score == 2:
        st.warning("🟡 Medium Risk - Take care of diet")
    else:
        st.success("✅ Low Risk - Keep healthy!")

st.write("Made by Sujata | DiabePredict")
