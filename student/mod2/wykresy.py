import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("student/mod2/energydata_complete.csv")
df["date"] = pd.to_datetime(df["date"])

# dodajemy dzień i godzinę
df["hour"] = df["date"].dt.hour
df["day"] = df["date"].dt.date

# --- 1. Zużycie energii w czasie (trend) ---
plt.figure()
plt.plot(df["date"], df["Appliances"])
plt.title("Zużycie energii w czasie")
plt.xlabel("Data")
plt.ylabel("Wh")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("student/mod2/energy_time.png")

# --- 2. Średnie zużycie energii w ciągu dnia ---
avg_hour = df.groupby("hour")["Appliances"].mean()

plt.figure()
plt.plot(avg_hour.index, avg_hour.values)
plt.title("Średnie zużycie energii w zależności od godziny")
plt.xlabel("Godzina")
plt.ylabel("Średnie zużycie (Wh)")
plt.savefig("student/mod2/energy_by_hour.png")

# --- 3. Temperatura vs zużycie ---
plt.figure()
plt.scatter(df["T1"], df["Appliances"])
plt.title("Temperatura (kuchnia) vs Zużycie energii")
plt.xlabel("Temperatura (°C)")
plt.ylabel("Zużycie energii")
plt.savefig("student/mod2/temp_vs_energy.png")

# --- 4. Wilgotność vs energia ---
plt.figure()
plt.scatter(df["RH_1"], df["Appliances"])
plt.title("Wilgotność vs Zużycie energii")
plt.xlabel("Wilgotność (%)")
plt.ylabel("Zużycie energii")
plt.savefig("student/mod2/humidity_vs_energy.png")

# --- 5. Boxplot (rozkład zużycia energii) ---
plt.figure()
plt.boxplot(df["Appliances"])
plt.title("Rozkład zużycia energii (boxplot)")
plt.savefig("student/mod2/boxplot_energy.png")

plt.show()

plt.show()