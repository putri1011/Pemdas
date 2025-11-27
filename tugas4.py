# ====== DATA LOGIN ======
akun = [
    ("putri", "123"),
    ("budi", "456"),
    ("lili", "000")
]

# Variabel untuk menghitung percobaan login
percobaan = 0
sukses = False

# ====== PROSES LOGIN ======
while percobaan < 3:  # while = perulangan selama kondisi True
    print("---LOGIN---")
    user = input("Username: ")
    pw = input("Password: ")

    if (user, pw) in akun:
        print("Login Berhasil!\n")
        sukses = True
        break  # keluar dari loop kalau login berhasil
    else:
        percobaan += 1
        print("Username atau Password salah!\n")

if not sukses:
    print("Akun diblokir!")
    quit()  

# ====== INPUT JUMLAH RUMAH ======
while True:
    try:
        n = int(input("Masukkan Jumlah Rumah Tangga: "))
        if n > 0:
            break
        else:
            print("Jumlah harus lebih dari 0\n")
    except:
        print("Input harus angka!\n")


# ====== DATA DASAR KOMPOSISI DAN PENGURANG ======
komposisi = {
    "organik": 0.5,
    "anorganik": 0.3,
    "b3": 0.05,
    "lainnya": 0.15,
    # campuran = rata-rata dari semua
    "campuran": (0.5 + 0.3 + 0.05 + 0.15) / 4
}

pengurang = {
    "tidak": 0.0,
    "rendah": -0.10,
    "sedang": -0.20,
    "tinggi": -0.35
}

total_semua = 0
produksi_orang = 1.0  # rata-rata produksi sampah per orang (kg/hari)


# ====== INPUT DATA PER RUMAH ======
for i in range(1, n + 1):
    print(f"\n--- Data Rumah Ke-{i} ---")
    nama = input("Nama Kepala Keluarga: ")

    # --- Input jumlah anggota ---
    while True:
        try:
            anggota = int(input("Jumlah Anggota: "))
            if anggota > 0:
                break
            else:
                print("Anggota harus > 0\n")
        except:
            print("Input harus angka!\n")

    # --- Input usia dominan ---
    usia_list = ["anak", "remaja", "dewasa", "lansia"]
    while True:
        usia = input("Usia dominan (anak/remaja/dewasa/lansia): ").lower()
        if usia in usia_list:
            break
        else:
            print("Input salah, coba lagi!\n")

    # --- Input jenis sampah ---
    while True:
        jenis = input("Jenis sampah dominan (organik/anorganik/b3/lainnya/campuran): ").lower()
        if jenis in komposisi:
            break
        else:
            print("Input salah, coba lagi!\n")

    # --- Input kebiasaan daur ulang ---
    while True:
        daur = input("Kebiasaan daur ulang (tidak/rendah/sedang/tinggi): ").lower()
        if daur in pengurang:
            break
        else:
            print("Input salah, coba lagi!\n")

    # ====== PERHITUNGAN SAMPAH ======
    total_awal = anggota * produksi_orang
    total_akhir = total_awal * (1 + pengurang[daur])  # dikurangi sesuai kebiasaan daur ulang
    total_semua += total_akhir

    # Rincian komposisi
    if jenis == "campuran":
        org = total_akhir * 0.25
        anorg = total_akhir * 0.25
        b3 = total_akhir * 0.25
        lain = total_akhir * 0.25
    else:
        org = total_akhir * komposisi["organik"]
        anorg = total_akhir * komposisi["anorganik"]
        b3 = total_akhir * komposisi["b3"]
        lain = total_akhir * komposisi["lainnya"]

    # ====== SARAN BERDASARKAN JENIS SAMPAH ======
    if jenis == "organik":
        saran = "Sebaiknya buat kompos dari sampah organik."
    elif jenis == "anorganik":
        saran = "Pisahkan plastik untuk di daur ulang."
    elif jenis == "b3":
        saran = "Sampah B3 buang ke tempat khusus."
    elif jenis == "lainnya":
        saran = "Kurangi sampah sekali pakai."
    elif jenis == "campuran":
        saran = "Pisahkan jenis sampah agar lebih mudah diolah dan berkurang volumenya."
    else:
        saran = "Pisahkan sampah lebih baik agar mudah di daur ulang."

    # ====== OUTPUT PER RUMAH ======
    print("\n--- HASIL ---")
    print("Nama Kepala Keluarga:", nama)
    print(f"Total awal: {total_awal:.2f} kg")
    print(f"Total akhir (setelah daur ulang): {total_akhir:.2f} kg\n")
    print("Rincian komposisi:")
    print(f"  Organik   : {org:.2f} kg")
    print(f"  Anorganik : {anorg:.2f} kg")
    print(f"  B3        : {b3:.2f} kg")
    print(f"  Lainnya   : {lain:.2f} kg")
    print("Saran:", saran)
    print("----------------------------")


# ====== REKAP AKHIR ======
print("\n==== REKAP TOTAL ====")
print(f"Total gabungan semua rumah: {total_semua:.2f} kg/hari")
print("Program selesai, terima kasih.")
