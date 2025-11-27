siswa =[
   ["Alice", [85, 90, 88]],
   ["Bob", [78, 82, 85]],
   ["Charlie", [92,88,90]]
]

rata_siswa = {}
for nama, nilai in siswa:
   rata = sum(nilai) / len(nilai)
   rata_siswa[nama] = rata
   print(f"Rata-rata {nama}: {rata:.2f}")