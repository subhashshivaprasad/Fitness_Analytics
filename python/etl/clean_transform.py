import os
import pandas as pd

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "../.."))
RAW = os.path.join(ROOT, "data", "raw", "synthetic_fitness.csv")
PROC_DIR = os.path.join(ROOT, "data", "processed")
os.makedirs(PROC_DIR, exist_ok=True)

def main():
    df = pd.read_csv(RAW, parse_dates=["date"])
    # Basic cleaning
    df = df.dropna()
    df = df[df["steps"] >= 0]
    df["bmi"] = df["weight_kg"] / ((df["height_cm"]/100)**2)
    # Aggregate to user-week for modeling
    df["week"] = df["date"].dt.to_period("W").apply(lambda r: r.start_time)
    agg = df.groupby(["user_id","week","gender","age"], as_index=False).agg({
        "steps":"mean",
        "active_minutes":"mean",
        "calories_burned":"mean",
        "workouts":"sum",
        "resting_hr":"mean",
        "vo2_estimate":"mean",
        "bmi":"mean",
        "recommendation_click":"mean"
    })
    # Create label: whether user clicked at least once this week
    agg["clicked_week"] = (agg["recommendation_click"] > 0.5).astype(int)
    agg.rename(columns={"week":"week_start"}, inplace=True)
    # Save artifacts
    modeling_ds = os.path.join(PROC_DIR, "modeling_dataset.csv")
    agg.to_csv(modeling_ds, index=False)
    print(f"Saved {modeling_ds} with {len(agg)} rows.")

if __name__ == "__main__":
    main()
