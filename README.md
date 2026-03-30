# 💤 Sleep Quality Predictor

A Machine Learning web application built with **Streamlit** that
predicts a user's sleep quality based on lifestyle and health metrics.

## 🚀 Features

-   Predicts sleep quality using ML model
-   Clean and interactive UI
-   Based on real dataset (Kaggle Sleep Health & Lifestyle)

## 🛠️ Tech Stack

-   Python
-   Streamlit
-   scikit-learn
-   pandas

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

## ▶️ How to Run

1.  Install dependencies: pip install -r requirements.txt

2.  Train model:

-   Open notebook
-   Run all cells

3.  Run app: streamlit run app.py

## 📊 Input Features

-   Age
-   Gender
-   Sleep Duration
-   Physical Activity Level
-   Stress Level
-   BMI Category
-   Heart Rate
-   Daily Steps
-   Blood Pressure
-   Sleep Disorder

## 🎯 Output

Predicts Sleep Quality: - Good 🌟 - Average 😐 - Poor 🥱

## 💡 Future Improvements

-   Deploy online
-   Add graphs
-   Improve accuracy

------------------------------------------------------------------------

Made with ❤️ by Xe54z
