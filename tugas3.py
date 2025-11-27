print("----Program Rekomendasi Asupan Air Harian----")

ulang = "y"
while ulang == "y":
    # Input data pasien
    nama = input("Nama pasien: ")
    usia = int(input("Usia (tahun): "))

    # Cek usia di bawah 3 tahun
    if usia < 3:
        print(f"\n{nama} masih berusia {usia} tahun, jadi masih diberi ASI.")
    else:
        gender = input("Jenis kelamin (L/P): ")
        aktivitas = input("Tingkat aktivitas (sedentari/ringan/sedang/berat/atlet): ")
        kondisi = input("Kondisi kesehatan (tidak ada/hamil/demam/penyakit ginjal/penyakit jantung): ")

        # Menentukan kebutuhan dasar berdasarkan usia dan jenis kelamin
        if 3 <= usia <= 18:
            if gender == "l":
                dasar = 1.6
            elif gender == "p":
                dasar = 1.4
            else:
                print("Jenis kelamin tidak valid! Gunakan L untuk laki-laki, P untuk perempuan.")
                dasar = 0
        elif 19 <= usia <= 64:
            if gender == "l":
                dasar = 2.5
            elif gender == "p":
                dasar = 2.0
            else:
                print("Jenis kelamin tidak valid! Gunakan L untuk laki-laki, P untuk perempuan.")
                dasar = 0
        else:  # usia ≥ 65
            if gender == "l":
                dasar = 2.0
            elif gender == "p":
                dasar = 1.8
            else:
                print("Jenis kelamin tidak valid! Gunakan L untuk laki-laki, P untuk perempuan.")
                dasar = 0

        # Tambahan dari aktivitas
        if aktivitas == "sedentari":
            tambahan_aktivitas = 0.0
        elif aktivitas == "ringan":
            tambahan_aktivitas = 0.3
        elif aktivitas == "sedang":
            tambahan_aktivitas = 0.5
        elif aktivitas == "berat":
            tambahan_aktivitas = 0.8
        elif aktivitas == "atlet":
            tambahan_aktivitas = 1.0
        else:
            print("Aktivitas tidak valid, gunakan: sedentari, ringan, sedang, berat, atlet.")
            tambahan_aktivitas = 0

        # Tambahan/pengurangan dari kondisi kesehatan
        if kondisi == "tidak ada":
            tambahan_kondisi = 0.0
        elif kondisi == "hamil" or kondisi == "menyusui":
            tambahan_kondisi = 0.5
        elif kondisi == "demam" or kondisi == "infeksi":
            tambahan_kondisi = 0.7
        elif kondisi == "penyakit ginjal":
            tambahan_kondisi = -0.3
        elif kondisi == "penyakit jantung":
            tambahan_kondisi = -0.2
        else:
            print("Kondisi tidak dikenali, dihitung 0 liter tambahan.")
            tambahan_kondisi = 0.0

        total = dasar + tambahan_aktivitas + tambahan_kondisi

        print("--- Hasil Rekomendasi ---")
        print("Nama               :", nama)
        print("Usia               :", usia, "tahun")
        if gender == "l":
            print("Jenis kelamin      : Laki-laki")
        elif gender == "p":
            print("Jenis kelamin      : Perempuan")
        else:
            print("Jenis kelamin      : Tidak diketahui")
        print("Aktivitas          :", aktivitas)
        print("Kondisi kesehatan  :", kondisi)
        print("Kebutuhan dasar    :", dasar, "L")
        print("Penyesuaian total  :", tambahan_aktivitas + tambahan_kondisi, "L")
        print(">>> Total rekomendasi air harian:", round(total, 2), "liter\n")

    ulang = input("Ingin menghitung lagi? (y/n): ")

print("\nProgram selesai. Terima kasih!")
