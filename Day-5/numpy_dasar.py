import numpy as np

#Numpy array dari list biasa
radiasi =np.array([45.0, 480.5, -10.0, 950.2, 1500.0, 110.4, -5.0, 620.0])

#Boolean Filtering
penyaring= radiasi[(radiasi >= 0) & (radiasi <= 1200)]
print("Penyaring=", penyaring)

#statistic
print(f"Rata-rata:  {np.mean(penyaring):.2f}")
print(f"Maksimum: {np.max(penyaring):.2f}")
print(f"Minimum:  {np.min(penyaring):.2f}")
print(f"Std Dev: {np.std(penyaring):.2f}")

