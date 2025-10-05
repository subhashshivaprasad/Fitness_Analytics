from fastapi import FastAPI
from pydantic import BaseModel
from joblib import load
import os, pandas as pd

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "../.."))
MODEL_PATH = os.path.join(ROOT, "data", "processed", "model.joblib")

app = FastAPI(title="Fitness Recommendations API", version="1.0.0")

class UserWeek(BaseModel):
    user_id: int
    gender: str
    age: int
    steps: float
    active_minutes: float
    calories_burned: float
    workouts: float
    resting_hr: float
    vo2_estimate: float
    bmi: float

@app.get("/health")
def health():
    return {"status":"ok"}

@app.post("/predict")
def predict(input: UserWeek):
    if not os.path.exists(MODEL_PATH):
        return {"error":"Model not trained yet. Run python modeling/train_model.py"}
    pipe = load(MODEL_PATH)
    df = pd.DataFrame([input.dict()])
    # Add passthrough columns expected by pipeline
    df["week_start"] = pd.Timestamp("2025-01-01")
    pred = pipe.predict(df)[0]
    prob = float(pipe.predict_proba(df)[0,1])
    return {"clicked_week_pred": int(pred), "probability": prob}
