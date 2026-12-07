import pandas as pd
import numpy as np

df=pd.read_csv("Day-6/data_dasar.csv")
#mencetak sebelum membersihkan
print(df.isna().sum())
print(df.duplicated().sum())
#menghapus duplikat 
df=df.drop_duplicates()
df['irradiance']=pd.to_numeric(df['irradiance'], errors='coerce')
df=df[df['irradiance'] >= 0].copy()
df=df.dropna(subset=['irradiance'])
#mengisi NaN dengan median pada masing-masing kolomnya
df['suhu']=df['suhu'].fillna(df["suhu"].median())
df["kelembapan"]=df["kelembapan"].fillna(df["kelembapan"].median())

df=df.reset_index(drop=True)
df["kategori"]=np.where(df["irradiance"] >=300, "Tinggi", "Rendah")

print(df)
print(df.groupby("kategori")[["irradiance", "suhu"]].mean())
df.to_csv("Day-6/solar_bersih.csv", index=False)