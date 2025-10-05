import os
import pyodbc
import pandas as pd
from dotenv import load_dotenv

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "../.."))
CSV = os.path.join(ROOT, "data", "raw", "synthetic_fitness.csv")
load_dotenv()

def get_conn():
    # Expect env vars: SQLSERVER_SERVER, SQLSERVER_DB, SQLSERVER_USER, SQLSERVER_PASSWORD
    server = os.getenv("SQLSERVER_SERVER", "localhost")
    db = os.getenv("SQLSERVER_DB", "FitnessAnalytics")
    user = os.getenv("SQLSERVER_USER")
    pwd = os.getenv("SQLSERVER_PASSWORD")
    driver = os.getenv("SQLSERVER_DRIVER", "{ODBC Driver 18 for SQL Server}")
    if user and pwd:
        conn_str = f"DRIVER={driver};SERVER={server};DATABASE={db};UID={user};PWD={pwd};TrustServerCertificate=yes"
    else:
        conn_str = f"DRIVER={driver};SERVER={server};DATABASE={db};Trusted_Connection=yes;TrustServerCertificate=yes"
    return pyodbc.connect(conn_str)

def main():
    df = pd.read_csv(CSV)
    with get_conn() as conn:
        cur = conn.cursor()
        # Simple batch inserts (for demo). For big data, use BULK INSERT or bcp.
        sql = """INSERT INTO dbo.FitnessDaily
            (user_id, date, steps, active_minutes, calories_burned, workouts, workout_type,
             weight_kg, height_cm, age, gender, resting_hr, vo2_estimate, recommendation_click)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)"""
        for _, r in df.iterrows():
            cur.execute(sql, int(r.user_id), r.date, int(r.steps), int(r.active_minutes),
                        int(r.calories_burned), int(r.workouts), r.workout_type,
                        float(r.weight_kg), int(r.height_cm), int(r.age), r.gender,
                        int(r.resting_hr), float(r.vo2_estimate), int(r.recommendation_click))
        conn.commit()
    print(f"Inserted {len(df)} rows into dbo.FitnessDaily.")

if __name__ == "__main__":
    main()
