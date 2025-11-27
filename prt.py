nama_mahasiswa = []
nilai = []

jumlah_mahasiswa = 5

for i in range(jumlah_mahasiswa):
    nama = input(f"Masukkan nama mahasiswa ke-{i+1}: ")
    nilai_mahasiswa = float(input(f"Masukkan nilai {nama}: "))
    nama_mahasiswa.append(nama)
    nilai.append(nilai_mahasiswa)

print("\n---- Hasil Kelulusan ----")
for i in range(jumlah_mahasiswa):
    if nilai[i] < 60:
        print(f"{nama_mahasiswa[i]}: Tidak Lulus (Nilai = {nilai[i]})")
    else:
        print(f"{nama_mahasiswa[i]}: Lulus (Nilai = {nilai[i]})")

rata_rata = sum(nilai) / jumlah_mahasiswa
print("\nRata-rata nilai mahasiswa adalah:", rata_rata)
