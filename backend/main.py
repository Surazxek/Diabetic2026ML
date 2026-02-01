from fastapi import FastAPI
from fastapi.responses import HTMLResponse
import joblib
import pandas as pd

app = FastAPI()

# Load saved objects
model = joblib.load("model.pkl")
label_encoder = joblib.load("label_encoder.pkl")
columns = joblib.load("columns.pkl")

@app.get("/")
def welcome():
    return {
        "message": "Welcome to the ML Diabetes Readmission API 🚀"
    }

@app.post("/predict")
def predict(data: dict):
    df = pd.DataFrame([data])

    # One-hot encode
    df_encoded = pd.get_dummies(df)
    df_encoded = df_encoded.reindex(columns=columns, fill_value=0)

    pred = model.predict(df_encoded)[0]
    prob = model.predict_proba(df_encoded).max()

    return {
        "prediction": label_encoder.inverse_transform([pred])[0],
        "confidence": round(float(prob), 2)
    }

#  Run command => uvicorn main:app --reload
