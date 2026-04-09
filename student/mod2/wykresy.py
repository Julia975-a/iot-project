import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("student/mod2/iot_data.csv")

df["timestamp"] = pd.to_datetime(df["timestamp"])

plt.figure()
plt.plot(df["timestamp"], df["temperature"])
plt.title("Temperatura")
plt.savefig("student/mod2/temp.png")

plt.figure()
plt.plot(df["timestamp"], df["humidity"])
plt.title("Wilgotność")
plt.savefig("student/mod2/hum.png")

plt.show()