import streamlit as st

st.title("EV Smart AI Companion 🚗⚡")
st.subheader("Battery Health, Range Prediction & AI Assistant")

st.write("Welcome to your Week 1 demo version!")
st.write("This is a basic structure of the project. Future updates will include AI predictions and chatbot support.")

battery = st.slider("Battery Percentage", 0, 100, 50)
temp = st.number_input("Temperature (°C)", 0, 60, 25)
speed = st.number_input("Average Speed (km/h)", 0, 200, 50)

if st.button("Predict (Demo)"):
    st.success("Predicted Range: 180 km (Dummy Data)")
    st.info("Battery Health: 85% (Demo)")

st.caption("Developed by [Your Name] | Edunate Foundation Internship")
