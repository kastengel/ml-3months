
class  SmartSensor:
    def __init__(self, lokasi, kapasitas_maks):
        self.lokasi=lokasi
        self.kapasitas_maks=kapasitas_maks
        self.riwayat=[]
        self.errors = 0
    def catat_raw(self, raw_value):
        try:
            nilai = float(raw_value)
            if nilai >=0 and nilai <=self.kapasitas_maks:
                self.riwayat.append(nilai)
            else:
                self.errors += 1
        except (ValueError, TypeError):
            self.errors +=1

    def lapor(self):
        if len(self.riwayat)==0:
            print("tidak ada data")
            return

        rata = sum(self.riwayat) / len(self.riwayat)
        print(f"Lokasi: {self.lokasi}")
        print(f"Rata-rata: {rata:.2f} W/m2")
        print(f"Data: {self.riwayat}")
        print(f"Errors: {self.errors}")
        pass
    

data_masuk = ["45.0", "RUSAK", "480.5", None, "-10.0", "950.2", "1500.0", "ERROR"]
s = SmartSensor("Atap A", 1200)
for d in data_masuk:
    s.catat_raw(d)
s.lapor()