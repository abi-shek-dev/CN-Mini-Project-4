import streamlit as st
import pandas as pd
import joblib
import os

# --- 1. DESIGN & PAGE SETUP ---
st.set_page_config(page_title="Sleep Quality Predictor", page_icon="🌙", layout="centered")

st.markdown("""
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Poppins:wght@300;400;600&display=swap');
    html, body, [class*="css"]  {
        font-family: 'Poppins', sans-serif;
    }
    .stButton>button {
        background-color: #6C63FF;
        color: white;
        border-radius: 8px;
        padding: 10px 24px;
        border: none;
    }
    .stButton>button:hover {
        background-color: #5A52D5;
    }
    </style>
    """, unsafe_allow_html=True)

# --- 2. LOAD THE MACHINE LEARNING MODEL ---
@st.cache_resource
def load_model():
    model_path = "models/sleep_model.pkl"
    if os.path.exists(model_path):
        return joblib.load(model_path)
    return None

model_data = load_model()

# --- 3. HEADER SECTION ---
st.title("🌙 Sleep Quality Predictor") 
st.subheader("Powered by Real-World Kaggle Health Data")
st.divider()

if not model_data:
    st.error("⚠️ Model not found! Please run the Jupyter Notebook first.")
    st.stop()

# --- 4. INPUT SECTION ---
st.write("### 📝 Enter Your Health Data")

col1, col2 = st.columns(2)

with col1:
    age = st.number_input("Age", min_value=10, max_value=100, step=1, value=25)
    gender = st.selectbox("Gender", ["Male", "Female"])
    sleep_duration = st.number_input("Sleep Duration (in hours)", min_value=0.0, max_value=24.0, step=0.5, value=7.0)
    bmi = st.selectbox("BMI Category", ["Normal", "Overweight", "Obese"])

with col2:
    physical_activity = st.number_input("Physical Activity (minutes/day)", min_value=0, step=10, value=45)
    stress_level = st.slider("Stress Level", min_value=1, max_value=10, step=1, value=5)
    heart_rate = st.number_input("Resting Heart Rate (bpm)", min_value=40, max_value=120, step=1, value=70)

st.divider()

# --- 5. BUTTONS ---
col3, col4 = st.columns(2)
with col3:
    predict_btn = st.button("🔮 Predict Sleep Quality", use_container_width=True)
with col4:
    if st.button("🔄 Reset Inputs", use_container_width=True):
        st.rerun()

# --- 6. PREDICTION LOGIC ---
if predict_btn:
    st.write("### 📊 Prediction Results")
    
    # Map text inputs to exactly what the model learned from the Kaggle dataset
    gender_map = {"Female": 0, "Male": 1}
    bmi_map = {"Normal": 0, "Obese": 1, "Overweight": 2}
    
    # Format the data
    user_data = pd.DataFrame([{
        'Age': age,
        'Gender': gender_map[gender],
        'Sleep Duration': sleep_duration,
        'Physical Activity Level': physical_activity,
        'Stress Level': stress_level,
        'BMI Category': bmi_map[bmi],
        'Heart Rate': heart_rate
    }])
    
    # Ensure columns match the training phase
    user_data = user_data[model_data['features']]
    
    # Make prediction
    model = model_data['model']
    prediction = model.predict(user_data)[0]
    
    # Display the result
    if prediction == "Good":
        st.success(f"**Predicted Sleep Quality: {prediction}** 🌟")
    elif prediction == "Average":
        st.warning(f"**Predicted Sleep Quality: {prediction}** 😐")
    else:
        st.error(f"**Predicted Sleep Quality: {prediction}** 😫")
        
    # Provide Actionable Insights
    st.write("#### 💡 Suggestions/Tips for you:")
    tips_given = False
    
    if physical_activity < 30:
        st.info("🏃‍♂️ Try to get at least 30 minutes of physical activity daily to improve sleep.")
        tips_given = True
    if stress_level >= 7:
        st.info("🧘‍♀️ High stress detected! Consider a 5-minute meditation before sleeping.")
        tips_given = True
    if heart_rate > 80:
        st.info("❤️ Your resting heart rate is a bit high. Deep breathing exercises can help lower it before bed.")
        tips_given = True
    if bmi != "Normal":
        st.info("🥗 Maintaining a healthy diet alongside your exercise can significantly boost deep sleep.")
        tips_given = True
        
    if not tips_given:
        st.info("🌟 Great job! Your health habits look solid. Keep it up!")