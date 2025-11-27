print("Menggunakan for loop:")
nama = input("Masukan nama: ")
for i in range(5):
    print(f"{i+1}. {nama}")

print("Menggunakan while loop:")
i = 0
while i < 5:
    print(f"{i+1}. {nama}")
    i += 1