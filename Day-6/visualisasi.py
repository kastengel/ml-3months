import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("Day-6/solar_bersih.csv")

#Grafik Pertama - Line Plot
plt.figure(figsize=(8,4))
plt.plot(df["jam"], df["irradiance"], marker="o")
plt.title("Tren Radiasi Matahari")
plt.xlabel("Jam")
plt.ylabel("Irradiance (W/m2)")
plt.grid(True)
plt.savefig("Day-6/tren_radiasi.png")
plt.show
#Grafik Kedua - Scatter Plot
plt.figure(figsize=(6,4))
plt.scatter(df["irradiance"], df['jam'],)
plt.title("Suhu VS Radiasi Matahari")
plt.xlabel("Suhu (C)")
plt.ylabel("Irradiance (W/m2)")
plt.grid(True)
plt.savefig("Day-6/SuhuVRadiasi.png")
plt.show