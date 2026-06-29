import os
import joblib
import pandas as pd

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MODEL_PATH = os.path.join(BASE_DIR, "models", "disease_model.pkl")

model = joblib.load(MODEL_PATH)

def predict_disease(data):

    df = pd.DataFrame([data])

    prediction = model.predict(df)[0]
    probability = model.predict_proba(df)[0][1]

    if prediction == 1:
        result = "Disease Detected"
    else:
        result = "No Disease"

    return result, probability