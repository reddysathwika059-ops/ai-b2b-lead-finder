import os
import pandas as pd

DATA_FILE = "data/sample_leads.csv"
OUTPUT_DIR = "output"
INDUSTRY_WEIGHT = {
    "Solar EPC": 30,
    "Telecom": 30,
    "Municipal": 25,
    "Infrastructure": 20,
    "Agriculture": 15,
}

def score_lead(row):
    industry = INDUSTRY_WEIGHT.get(row["industry"], 10)
    need = float(row["need_score"]) * 4
    signal = 20 if str(row["recent_project_signal"]).strip().lower() in ("yes", "true", "1") else 0
    size = 10 if float(row["company_size"]) >= 100 else 5
    return min(100, industry + need + signal + size)

def priority(score):
    if score >= 75:
        return "High"
    if score >= 50:
        return "Medium"
    return "Low"

def load_and_score(path=DATA_FILE):
    df = pd.read_csv(path)
    df["lead_score"] = df.apply(score_lead, axis=1)
    df["priority"] = df["lead_score"].apply(priority)
    return df.sort_values("lead_score", ascending=False).reset_index(drop=True)

def main():
    df = load_and_score()
    print(df.to_string(index=False))
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    df.to_csv(os.path.join(OUTPUT_DIR, "scored_leads.csv"), index=False)
    print("\nSaved output/scored_leads.csv")

if __name__ == "__main__":
    main()
