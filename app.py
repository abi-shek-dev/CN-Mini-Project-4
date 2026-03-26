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
@st.cache_resource # This keeps the model loaded in memory so it's fast
def load_model():
    model_path = "models/sleep_model.pkl"
    if os.path.exists(model_path):
        return joblib.load(model_path)
    return None

model_data = load_model()

# --- 3. HEADER SECTION ---
st.title("🌙 Sleep Quality Predictor") 
st.subheader("A smart way to monitor and improve your sleep")
st.divider()

if not model_data:
    st.error("⚠️ Model not found! Please run the Jupyter Notebook first to generate 'models/sleep_model.pkl'.")
    st.stop()

# --- 4. INPUT SECTION ---
st.write("### 📝 Enter Your Daily Data")

col1, col2 = st.columns(2)

with col1:
    sleep_duration = st.number_input("Sleep Duration (in hours)", min_value=0.0, max_value=24.0, step=0.5, value=7.0)
    caffeine_intake = st.selectbox("Caffeine Intake", ["None", "Low", "Moderate", "High"])
    interruptions = st.radio("Sleep Interruptions (Woke up during the night?)", ["No", "Yes"])

with col2:
    exercise_duration = st.number_input("Exercise Duration (Minutes)", min_value=0, step=10, value=30)
    screen_time = st.number_input("Screen Time Before Bed (Minutes)", min_value=0, step=10, value=60)
    stress_level = st.slider("Stress Level", min_value=0, max_value=10, step=1, value=5)
    mood = st.selectbox("Mood Before Sleep", ["Happy", "Neutral", "Sad", "Anxious"])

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
    
    # 1. Map text inputs to the numbers the model expects (alphabetical order based on pandas cat.codes)
    caffeine_map = {"High": 0, "Low": 1, "Moderate": 2, "None": 3}
    mood_map = {"Anxious": 0, "Happy": 1, "Neutral": 2, "Sad": 3}
    int_map = {"No": 0, "Yes": 1}
    
    # 2. Format the user's data exactly how the model was trained
    user_data = pd.DataFrame([{
        'Sleep_Duration': sleep_duration,
        'Exercise_Duration': exercise_duration,
        'Screen_Time': screen_time,
        'Stress_Level': stress_level,
        'Caffeine_Intake': caffeine_map[caffeine_intake],
        'Mood': mood_map[mood],
        'Interruptions': int_map[interruptions]
    }])
    
    # Ensure columns match the training features exactly
    user_data = user_data[model_data['features']]
    
    # 3. Make the prediction
    model = model_data['model']
    prediction = model.predict(user_data)[0]
    
    # Display the result
    if prediction == "Good":
        st.success(f"**Predicted Sleep Quality: {prediction}** 🌟")
    elif prediction == "Average":
        st.warning(f"**Predicted Sleep Quality: {prediction}** 😐")
    else:
        st.error(f"**Predicted Sleep Quality: {prediction}** 😫")
        
    # Provide Actionable Insights based on the inputs
    st.write("#### 💡 Suggestions/Tips for you:")
    tips_given = False
    
    if screen_time > 60:
        st.info("📉 Try reducing screen time to under an hour before bed. The blue light messes with your melatonin.")
        tips_given = True
    if exercise_duration < 20:
        st.info("🏃‍♂️ Even 20 minutes of light exercise during the day can significantly boost your deep sleep.")
        tips_given = True
    if caffeine_intake in ["Moderate", "High"]:
        st.info("☕ Try cutting off caffeine a few hours earlier in the day.")
        tips_given = True
    if stress_level >= 7:
        st.info("🧘‍♀️ Your stress levels are high. Consider a 5-minute meditation or reading before sleeping.")
        tips_given = True
        
    if not tips_given:
        st.info("🌟 Great job! Your habits look solid. Keep it up for consistent sleep.")