import pandas as pd
import matplotlib.pyplot as plt

# Load data
df = pd.read_csv("data/motor_data.csv")

print("=== DATI MOTORE ===")
print(df)

# Statistiche
mean_current = df["current"].mean()
std_current = df["current"].std()
mean_temp = df["temperature"].mean()

print(f"\nMedia corrente: {mean_current:.2f} A")
print(f"Deviazione corrente: {std_current:.2f} A")
print(f"Media temperatura: {mean_temp:.2f} °C")

# Grafico corrente
plt.figure()
plt.plot(df["time"], df["current"], label="Corrente")
plt.xlabel("Time")
plt.ylabel("Current (A)")
plt.title("Motor Current")
plt.legend()
plt.show()

# Grafico temperatura
plt.figure()
plt.plot(df["time"], df["temperature"], label="Temperatura")
plt.xlabel("Time")
plt.ylabel("Temperature (°C)")
plt.title("Motor Temperature")
plt.legend()
plt.show()
