# 🌙 Sleep Quality Predictor

A Machine Learning web application built with Python and Streamlit that predicts a user's sleep quality (Good, Average, Poor) based on daily health and lifestyle metrics. 

This project utilizes real-world data from the [Kaggle Sleep Health and Lifestyle Dataset](https://www.kaggle.com/datasets/uom190346a/sleep-health-and-lifestyle-dataset) to analyze how factors like physical activity, stress, and BMI impact overall rest.

## ✨ Features
* **Machine Learning Prediction:** Uses a trained Random Forest Classifier to evaluate health data and predict sleep quality.
* **Interactive Web UI:** Built with Streamlit for a clean, responsive, and user-friendly experience.
* **Personalized Health Insights:** Provides actionable, dynamic tips based on the user's specific inputs (e.g., warnings for high resting heart rate or high stress).
* **Edge-Case Handling:** The training pipeline includes synthetic data injection to ensure the model correctly identifies extreme sleep deprivation and high-stress scenarios.

## 🛠️ Technologies Used
* **Language:** Python
* **Frontend/UI:** Streamlit
* **Machine Learning:** scikit-learn (Random Forest Classifier)
* **Data Processing:** pandas, NumPy
* **Model Serialization:** joblib

## 📂 Project Structure
```text
sleep-quality-predictor/
│
├── data/
│   └── Sleep_health_and_lifestyle_dataset.csv  # The raw Kaggle dataset
│
├── notebooks/
│   └── model_training.ipynb                    # Jupyter Notebook for data cleaning & model training
│
├── models/
│   └── sleep_model.pkl                         # The exported scikit-learn model
│
├── app.py                                      # The main Streamlit web application
├── requirements.txt                            # Python dependencies
└── README.md                                   # Project documentation