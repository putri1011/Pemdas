print("---Membuat dan Mengakses Dictionary---")
data_sampah = {
    "organik": {"jumlah": 120, "lokasi": "TPA Organik"},
    "anorganik": {"jumlah": 250, "lokasi": "Pusat Daur Ulang"},
    "B3": {"jumlah": 60, "lokasi": "Tempat Pengelolaan B3"}
}

print("Jumlah sampah anorganik (kg):", data_sampah["anorganik"]["jumlah"])
print("Lokasi pembuangan sampah B3:", data_sampah["B3"]["lokasi"])


print("---Menambah dan Memodifikasi Data dalam Dictionary---")
data_sampah["elektronik"] = {
    "jumlah": 40,
    "lokasi": "Pusat Pengelolaan Elektronik"
}

data_sampah["organik"]["jumlah"] = 130

print("\nData sampah setelah pembaruan:")
for jenis, info in data_sampah.items():
    print(f"- {jenis}: {info['jumlah']} kg, lokasi: {info['lokasi']}")


print("---Mengelompokkan dengan if-else---")
print("\nStatus pengelolaan tiap jenis sampah:")
for jenis_sampah, info in data_sampah.items():
    jumlah = info["jumlah"]

    if jumlah > 100:
        print(f"Pengelolaan intensif diperlukan untuk {jenis_sampah}")
    else:
        print(f"{jenis_sampah} dalam batas aman")
