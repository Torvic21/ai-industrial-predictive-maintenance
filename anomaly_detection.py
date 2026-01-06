import pandas as pd
import matplotlib.pyplot as plt
from sklearn.ensemble import IsolationForest
from pathlib import Path

# Path setup
BASE_DIR = Path(__file__).parent
data_path = BASE_DIR / "data" / "motor_data.csv"

# Load data
df = pd.read_csv(data_path)

# Features for AI
X = df[["current", "temperature"]]

# Train AI model
model = IsolationForest(contamination=0.15, random_state=42)
df["anomaly"] = model.fit_predict(X)

# Convert output
df["status"] = df["anomaly"].map({1: "OK", -1: "ANOMALIA"})

print("\n=== RISULTATO AI ===")
print(df[["time", "current", "temperature", "status"]])

# Plot result
plt.figure()
plt.plot(df["time"], df["current"], label="Corrente")
plt.scatter(
    df[df["status"] == "ANOMALIA"]["time"],
    df[df["status"] == "ANOMALIA"]["current"],
    color="red",
    label="Anomalie AI",
    marker="x",
)
plt.xlabel("Time")
plt.ylabel("Current (A)")
plt.title("AI Anomaly Detection - Motor Current")
plt.legend()
plt.show()
