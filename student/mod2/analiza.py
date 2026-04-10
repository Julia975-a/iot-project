import pandas as pd

df = pd.read_csv("student/mod2/energydata_complete.csv")

print("Statystyki:")
print(df.describe())

print("\nKorelacje:")
print(df.corr(numeric_only=True)["Appliances"].sort_values(ascending=False))