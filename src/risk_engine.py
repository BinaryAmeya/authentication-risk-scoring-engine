import pandas as pd

INPUT_FILE = "data/login_events.csv"
OUTPUT_FILE = "output/risk_scores.csv"

df = pd.read_csv(INPUT_FILE)

def calculate_risk(row):
    risk = 0
    reasons = []

    # Sensitive account
    if row["username"] == "admin":
        risk += 30
        reasons.append("Sensitive account")

    # Failed login
    if row["status"] == "failed":
        risk += 25
        reasons.append("Failed authentication")

    # Unusual login hour
    if row["hour"] < 6 or row["hour"] > 22:
        risk += 20
        reasons.append("Unusual login time")

    # New IP
    if row["is_new_ip"] == "yes":
        risk += 25
        reasons.append("New IP address")

    risk = min(risk, 100)

    return pd.Series([risk, ", ".join(reasons)])

df[["risk_score", "risk_reason"]] = df.apply(calculate_risk, axis=1)

df["risk_level"] = pd.cut(
    df["risk_score"],
    bins=[0, 39, 69, 100],
    labels=["LOW", "MEDIUM", "HIGH"]
)

df.to_csv(OUTPUT_FILE, index=False)

print("Authentication risk scoring completed.")
