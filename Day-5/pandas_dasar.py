import pandas as pd

#baca file
df=pd.read_csv("Day-2/solar_sample.csv")
print(df.head())
print(df.describe())

#Filter =>0 dalam sebaris
df_bersih=df[df["irradiance"] >= 0].copy()

#Tambah Kolom Baru
df_bersih["irradiance_kw"]=df_bersih["irradiance"]/1000
print(df_bersih)