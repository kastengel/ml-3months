import csv

valid_irradiance = []
with open("day-2/solar_sample.csv","r") as f:
    sample=csv.DictReader(f)
    for data in sample:
        irradiance=float(data["irradiance"])
        if irradiance >= 0:
            valid_irradiance.append(irradiance)

print("Data valid:", valid_irradiance)
rata_rata=sum(valid_irradiance)/len(valid_irradiance)
print(f"Rata-rata: {rata_rata:.2f}")