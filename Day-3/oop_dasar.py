class SolarPanel:
    def __init__(self, lokasi, kapasitas_maks):
        self.lokasi=lokasi
        self.kapasitas_maks=kapasitas_maks
        self.riwayat=[]

    def catat(self, nilai):
        if nilai >=0 and nilai <= self.kapasitas_maks:
            self.riwayat.append(nilai)
    
    def statistik(self):
        if len(self.riwayat) == 0:
            print("tidak ada data")
            return
        rata = sum(self.riwayat) / len(self.riwayat)
        print(f"Lokasi: {self.lokasi}")
        print(f"Data: {self.riwayat}")
        print(f"Rata-rata: {rata:.2f} W/m2")



panel_a = SolarPanel("Atap A", 1200)
panel_a.catat(450.2)
panel_a.catat(620.4)
panel_a.catat(1500.0)   # invalid, > 1200, dibuang
panel_a.catat(310.8)
panel_a.statistik()

print("---")

panel_b = SolarPanel("Area Parkir", 1000)
panel_b.catat(300.5)
panel_b.catat(-50.0)    # invalid, < 0, dibuang
panel_b.catat(750.0)
panel_b.statistik()