print("-----List 3 Nama Tampilkan yang pertama dan terakhir-----")

teman = ["lili", "lulu", "lala"]

print("Teman Pertama: ", teman[0])
print("Teman Terakhir: ", teman[-1])

print("-----------------------------------")

print("-----ambil tiga angka terakhir dan hitung totalnya-----")

angka = [10, 20, 30, 40, 50]
tiga_terakhir = angka[-3:]
total = sum(tiga_terakhir)

print("Tiga Angka Terakhir: ", tiga_terakhir)
print("Totalnya: ", total)

print("-----------------------------------")

print("-----kuadrat dari angka (1-5)-----")

kuadrat = [x ** 2 for x in range(1, 6)]

print(kuadrat)

print("-----------------------------------")

print("-----data siswa yang berisi dan list nilai-----")

siswa =[
   ["Alice", [85, 90, 88]],
   ["Bob", [78, 82, 85]],
   ["Charlie", [92, 88, 90]]
]

rata_siswa = {}
for nama, nilai in siswa:
   rata = sum(nilai) / len(nilai)
   rata_siswa[nama] = rata


   print(f"Rata-rata {nama}: {rata:.2f}")