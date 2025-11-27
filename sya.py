# Program Hitung Sampah Harian Rumah Tangga
# dibuat untuk latihan (dengan login dan perhitungan total)

# data akun dummy
akun = [
    ("putri", "123"),
    ("budi", "abc"),
    ("admin", "000")
]

# proses login
percobaan = 0
sukses = False

while percobaan < 3:
    print("=== LOGIN ===")
    user = input("Username: ")
    pw = input("Password: ")

    if (user, pw) in akun:
        print("Login berhasil!\n")
        sukses = True
        break
    else:
        percobaan += 1
        print("Username atau password salah!\n")

if not sukses:
    print("Akun diblokir!")
    exit()

# mulai input rumah tangga
while True:
    try:
        n = int(input("Masukkan jumlah rumah tangga: "))
        if n > 0:
            break
        else:
            print("Jumlah harus lebih dari 0\n")
    except:
        print("Input harus angka!\n")

# persentase komposisi
komposisi = {
    "organik": 0.5,
    "anorganik": 0.3,
    "b3": 0.05,
    "lainnya": 0.15
}

# pengurang daur ulang
pengurang = {
    "tidak": 0.0,
    "rendah": -0.10,
    "sedang": -0.20,
    "tinggi": -0.35
}

total_semua = 0
produksi_orang = 1.0   # 1 kg/orang/hari

print("\n=== INPUT DATA ===\n")

for i in range(1, n + 1):
    print(f"Data Rumah ke-{i}")
    nama = input("Nama Kepala Keluarga: ")

    # jumlah anggota
    while True:
        try:
            anggota = int(input("Jumlah anggota: "))
            if anggota > 0:
                break
            else:
                print("Anggota harus > 0\n")
        except:
            print("Input harus angka!\n")

    # usia dominan
    usia_ok = ["anak", "remaja", "dewasa", "lansia"]
    while True:
        usia = input("Usia dominan (anak/remaja/dewasa/lansia): ").lower()
        if usia in usia_ok:
            break
        else:
            print("Input salah, coba lagi!\n")

    # jenis sampah
    jenis_ok = ["organik", "anorganik", "b3", "lainnya", "campuran"]
    while True:
        jenis = input("Jenis sampah (organik/anorganik/b3/lainnya/campuran): ").lower()
        if jenis in jenis_ok:
            break
        else:
            print("Input salah, coba lagi!\n")

    # kebiasaan daur ulang
    daur_ok = ["tidak", "rendah", "sedang", "tinggi"]
    while True:
        daur = input("Kebiasaan daur ulang (tidak/rendah/sedang/tinggi): ").lower()
        if daur in daur_ok:
            break
        else:
            print("Input salah, coba lagi!\n")

    # hitung total
    total_awal = anggota * produksi_orang
    total_akhir = total_awal * (1 + pengurang[daur])
    total_semua += total_akhir

    # rincian jenis
    org = total_akhir * komposisi["organik"]
    anorg = total_akhir * komposisi["anorganik"]
    b3 = total_akhir * komposisi["b3"]
    lain = total_akhir * komposisi["lainnya"]

    # saran singkat
    if jenis == "organik":
        saran = "Sebaiknya buat kompos dari sampah organik."
    elif jenis == "anorganik":
        saran = "Pisahkan plastik untuk didaur ulang."
    elif jenis == "b3":
        saran = "Sampah B3 buang ke tempat khusus."
    elif jenis == "lainnya":
        saran = "Kurangi sampah sekali pakai."
    else:
        saran = "Pisahkan sampah lebih baik agar mudah didaur ulang."

    # tampilkan hasil
    print("\n--- HASIL ---")
    print("Nama:", nama)
    print(f"Total Awal : {total_awal:.2f} kg")
    print(f"Total Akhir : {total_akhir:.2f} kg")
    print("Rincian:")
    print(f" Organik   : {org:.2f} kg")
    print(f" Anorganik : {anorg:.2f} kg")
    print(f" B3        : {b3:.2f} kg")
    print(f" Lainnya   : {lain:.2f} kg")
    print("Saran:", saran)
    print("-----------------------------\n")

# total akhir
print("=== REKAP TOTAL ===")
print(f"Total gabungan semua rumah: {total_semua:.2f} kg/hari")
print("Program selesai, terima kasih.")
