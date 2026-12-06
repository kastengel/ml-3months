import numpy as np

cuaca = np.array([
    [28.0, 75.0, 450.0],
    [32.5, 60.0, 890.0],
    [26.0, 85.0, 120.0],
    [30.0, 70.0, 620.0],
])

print("Cuaca: ", cuaca.shape)
print("Kolom: ", cuaca[:, 2])
print("Rata-rata: ",np.mean(cuaca, axis = 0))
print("Maksimum: 0", np.max(cuaca, axis = 0))

x=cuaca[:, :2]
y=cuaca[:, 2]
print("X Shape: ", x.shape)
print("Y Shape: ", y.shape)