import streamlit as st
import pandas as pd
import joblib
import os

# --- Load Model ---
current_dir = os.path.dirname(os.path.abspath(__file__))
model_path = os.path.join(current_dir, 'models', 'sleep_model.pkl')

@st.cache_resource
def load_model():
    try:
        return joblib.load(model_path)
    except FileNotFoundError:
        st.error("❌ Model file not found! Run model_training.ipynb first.")
        st.stop()

model = load_model()

# --- UI ---
st.set_page_config(page_title="Sleep Quality Predictor", page_icon="💤")

st.title("💤 Sleep Quality Predictor")
st.write("Enter your daily lifestyle details to predict your sleep quality.")

# Layout
col1, col2 = st.columns(2)

with col1:
    age = st.slider("Age", 18, 90, 25)
    gender = st.selectbox("Gender", ["Male", "Female"])
    occupation = st.selectbox(
        "Occupation",
        ["Software Engineer", "Doctor", "Teacher", "Sales Representative", "Student", "Other"]
    )
    sleep_duration = st.slider("Sleep Duration (hours)", 4.0, 12.0, 7.0)

with col2:
    activity = st.slider("Physical Activity Level", 0, 100, 50)
    stress = st.slider("Stress Level (0–10)", 0, 10, 5)
    bmi = st.selectbox("BMI Category", ["Normal", "Overweight", "Obese"])
    heart_rate = st.slider("Heart Rate", 50, 120, 75)
    steps = st.slider("Daily Steps", 0, 20000, 5000)

# Blood pressure input
st.subheader("🩺 Blood Pressure")
bp_col1, bp_col2 = st.columns(2)

with bp_col1:
    systolic = st.slider("Systolic", 90, 180, 120)

with bp_col2:
    diastolic = st.slider("Diastolic", 60, 120, 80)

# Sleep Disorder
sleep_disorder = st.selectbox(
    "Sleep Disorder",
    ["None", "Insomnia", "Sleep Apnea"]
)

# --- Prediction ---
if st.button("Predict Sleep Quality", type="primary"):

    # Create DataFrame EXACTLY like training
    input_data = pd.DataFrame([{
        "Gender": gender,
        "Age": age,
        "Occupation": occupation,
        "Sleep Duration": sleep_duration,
        "Physical Activity Level": activity,
        "Stress Level": stress,
        "BMI Category": bmi,
        "Heart Rate": heart_rate,
        "Daily Steps": steps,
        "Sleep Disorder": sleep_disorder,
        "Systolic": systolic,
        "Diastolic": diastolic
    }])

    try:
        prediction = model.predict(input_data)[0]

        st.subheader("🧠 Prediction Result")

        if prediction >= 7:
            st.success(f"🌟 Good Sleep Quality ({prediction})")

        elif prediction >= 5:
            st.warning(f"😐 Average Sleep Quality ({prediction})")

        else:
            st.error(f"🥱 Poor Sleep Quality ({prediction})")

        # --- Smart Tips ---
        st.subheader("💡 Suggestions")

        if stress > 7:
            st.write("⚠️ High stress detected → Try meditation or relaxation.")

        if sleep_duration < 6:
            st.write("⚠️ You are sleeping less → Aim for 7–8 hours.")

        if activity < 30:
            st.write("⚠️ Low physical activity → Try regular exercise.")

        if steps < 4000:
            st.write("⚠️ Very low steps → Increase daily movement.")

    except Exception as e:
        st.error(f"❌ Prediction failed: {e}")