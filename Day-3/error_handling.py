def parse_readings(raw_data):
    valid = []

for item in raw_data:
    try:
        nilai = float(item)
        if nilai >= 0:
            valid.append(nilai)
    except(ValueError, TypeError):
        print(f"Skip: {item}")
    return valid

raw_data=["45.0", "RUSAK", "480.5", None, "-10.0", "950.2", "ERROR"]