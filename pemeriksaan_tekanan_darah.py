print("---- Program Pemeriksaan Kesehatan ----")

nama = input("Nama: ")
sistolik = int(input("Tekanan darah sistolik (mmHg): "))
diastolik = int(input("Tekanan darah diastolik (mmHg): "))
nadi = int(input("Denyut nadi (bpm): "))

print(f"\nHasil Pemeriksaan untuk {nama}:")

# --- Pemeriksaan tekanan darah ---
if sistolik > 180 or diastolik > 120:
    print("Krisis hipertensi!!! Segera cari bantuan medis.")
elif sistolik > 140 or diastolik > 90:
    print("Hipertensi. Disarankan konsultasi ke dokter.")
elif 120 <= sistolik <= 139 or 80 <= diastolik <= 89:
    print("Prehipertensi. Perhatikan pola hidup sehat.")
elif sistolik < 120 and diastolik < 80:
    print("Tekanan darah normal.")
else:
    print("Data tekanan darah tidak dapat dikategorikan.")

# --- Pemeriksaan denyut nadi ---
if nadi > 100:
    print("Denyut nadi tinggi (>100 bpm). Periksa kondisi jantung.")
elif nadi < 60:
    print("Denyut nadi rendah (<60 bpm). Periksa gejala bradikardia.")
else:
    print("Denyut nadi normal (60-100 bpm).")
