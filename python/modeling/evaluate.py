import json, os, pandas as pd

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "../.."))
METRICS = os.path.join(ROOT, "data", "processed", "metrics.json")

def main():
    with open(METRICS) as f:
        m = json.load(f)
    print("Model Evaluation")
    print("================")
    for k,v in m.items():
        print(f"{k}: {v}")
    # Also print a short human summary
    uplift = m.get("accuracy_uplift_vs_baseline", 0)
    print(f"Accuracy uplift vs baseline: {uplift*100:.1f}%")

if __name__ == "__main__":
    main()
