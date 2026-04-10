import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("student/mod2/energydata_complete.csv")
df["date"] = pd.to_datetime(df["date"])

# --- AGREGACJA ---
df["day"] = df["date"].dt.date
df["hour"] = df["date"].dt.hour

daily = df.groupby("day")["Appliances"].mean()
hourly = df.groupby("hour")["Appliances"].mean()

# --- 1. Średnie dzienne zużycie ---
plt.figure()
plt.plot(daily.index, daily.values)
plt.title("Średnie dzienne zużycie energii")
plt.xlabel("Dzień")
plt.ylabel("Wh")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("student/mod2/daily_energy.png")

# --- 2. Zużycie w ciągu dnia ---
plt.figure()
plt.plot(hourly.index, hourly.values)
plt.title("Zużycie energii w zależności od godziny")
plt.xlabel("Godzina")
plt.ylabel("Średnie zużycie (Wh)")
plt.savefig("student/mod2/hourly_energy.png")

# --- 3. Temperatura vs energia (próbka) ---
sample = df.sample(1000)

plt.figure()
plt.scatter(sample["T1"], sample["Appliances"])
plt.title("Temperatura vs energia (próbka danych)")
plt.xlabel("Temperatura")
plt.ylabel("Energia")
plt.savefig("student/mod2/temp_vs_energy.png")

# --- 4. Histogram ---
plt.figure()
plt.hist(df["Appliances"], bins=50)
plt.title("Rozkład zużycia energii")
plt.xlabel("Wh")
plt.ylabel("Częstotliwość")
plt.savefig("student/mod2/histogram.png")

plt.show()