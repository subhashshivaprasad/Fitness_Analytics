import os, json
import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import OneHotEncoder
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline
from sklearn.metrics import accuracy_score, roc_auc_score
from sklearn.ensemble import GradientBoostingClassifier
from joblib import dump

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "../.."))
DATA = os.path.join(ROOT, "data", "processed", "modeling_dataset.csv")
OUT_DIR = os.path.join(ROOT, "data", "processed")
os.makedirs(OUT_DIR, exist_ok=True)

def main():
    df = pd.read_csv(DATA, parse_dates=["week_start"])
    # Targets & features
    y = df["clicked_week"].astype(int)

    # Drop columns that are identifiers or non-numeric timestamps
    drop_cols = ["clicked_week", "recommendation_click", "user_id", "week_start"]
    X = df.drop(columns=drop_cols)

    # Categorical & numeric splits
    cat = ["gender"]
    num = [c for c in X.columns if c not in cat]

    from sklearn.preprocessing import OneHotEncoder
    from sklearn.compose import ColumnTransformer

    pre = ColumnTransformer(
        transformers=[
            ("cat", OneHotEncoder(handle_unknown="ignore"), cat),
            ("num", "passthrough", num),
        ],
        remainder="drop",
    )

    pre = ColumnTransformer([("cat", OneHotEncoder(handle_unknown="ignore"), cat)],
                            remainder="passthrough")
    model = GradientBoostingClassifier(random_state=42)
    pipe = Pipeline([("pre", pre), ("model", model)])

    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.25, random_state=42, stratify=y)
    pipe.fit(X_train, y_train)
    preds = pipe.predict(X_test)
    proba = pipe.predict_proba(X_test)[:,1]

    # Metrics vs baseline
    majority = int(y_train.mean() >= 0.5)
    baseline_acc = (y_test == majority).mean()
    acc = accuracy_score(y_test, preds)
    auc = roc_auc_score(y_test, proba)

    uplift = (acc - baseline_acc) / baseline_acc if baseline_acc > 0 else np.nan

    metrics = {
        "accuracy": round(float(acc), 4),
        "baseline_accuracy": round(float(baseline_acc), 4),
        "accuracy_uplift_vs_baseline": round(float(uplift), 4),
        "roc_auc": round(float(auc), 4),
        "n_test": int(len(y_test))
    }
    with open(os.path.join(OUT_DIR,"metrics.json"), "w") as f:
        json.dump(metrics, f, indent=2)

    # Save feature importances (rough, post-encoding)
    # Grab GBM importances via model step
    gbm = pipe.named_steps["model"]
    importances = getattr(gbm, "feature_importances_", None)
    if importances is not None:
        # Create names: encoder expands gender; fetch from encoder after fit
        ohe = pipe.named_steps["pre"].named_transformers_["cat"]
        cat_names = list(ohe.get_feature_names_out(["gender"]))
        passthrough = [c for c in X.columns if c not in ["gender"]]
        colnames = cat_names + passthrough
        fi = pd.DataFrame({"feature": colnames, "importance": importances})
        fi.sort_values("importance", ascending=False, inplace=True)
        fi.to_csv(os.path.join(OUT_DIR, "feature_importance.csv"), index=False)

    dump(pipe, os.path.join(OUT_DIR, "model.joblib"))
    # Persist a slim copy of the test set for demo API
    demo = X_test.copy()
    demo["y_true"] = y_test.values
    demo.to_csv(os.path.join(OUT_DIR,"demo_scoring_set.csv"), index=False)
    print("Training complete. Metrics written to data/processed/metrics.json")

if __name__ == "__main__":
    main()
