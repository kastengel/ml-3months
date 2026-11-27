def clean_readings(readings):
    hasil=[]
    for x in readings:
        if x is not None and x >=0 and x <= 1200:
            hasil.append(x)
    return hasil
readings = [0, 120.5, -15.0, 450.2, 890.0, None, 1350.0, 620.4, -5.0, 310.8]
data_bersih=clean_readings(readings)

def classify_irradiance(value):
    if value < 100:
        return "Gelap Berawan/Berawan Tebal"
    elif value < 500:
        return "Cerah Berawan"
    else:
        return "Cerah Terik"

print(data_bersih)
print("jumlah data:", len(data_bersih))
print("rata-rata", sum(data_bersih)/len(data_bersih))

for x in data_bersih:
    label=classify_irradiance(x)
    print(f"{x}W/m2 -> {label}")