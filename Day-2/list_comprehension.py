readings = [0, 120.5, -15.0, 450.2, 890.0, None, 1350.0, 620.4, -5.0, 310.8]
data_bersih = [x for x in readings if x is not None and x >=0 and x <= 1200]
data_kw = [round(x/1000, 3) for x in data_bersih]
print(data_bersih)
print(data_kw)