def hitung_label(daftar_label):
    hasil = {}
    for rekap in daftar_label:
        if rekap in hasil:
            hasil[rekap]+=1
        else :
            hasil[rekap]=1

    return hasil


cuaca = ["Gelap", "Cerah Berawan", "Cerah Berawan", "Cerah Terik", "Cerah Terik", "Cerah Berawan"]
rekap = hitung_label(cuaca)
print(rekap)
print("Jumlah Cerah Terik:", rekap.get("Cerah Terik", 0))
print("Jumlah Hujan:", rekap.get("Hujan", 0))