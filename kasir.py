print("-----kasir toko-----")

nama_pegawai = input("Masukan Nama Pegawai: ")
nama_pembeli = input("Masukan Nama Pembeli: ")
jumlah_barang = int(input("Masukan Jumlah Barang: "))
total_semua = 0.0

for i in range(jumlah_barang):
	print(f"\nBarang ke-{i+1}")
	nama_barang = input("Nama Barang: ")
	harga_barang = float(input("Harga: "))
	jumlah = int(input("Jumlah Barang: "))

	subtotal = harga_barang * jumlah
	total_semua += subtotal
	print(f"subtotal {nama_barang} : Rp{subtotal}")

print("-----RINCIAN BELANJA-----")
print(f"kasir: {nama_pegawai} \nnama pembeli: {nama_pembeli} \ntotal semua: Rp{total_semua}")

total_bayar = total_semua
print(f"total_bayar: Rp{total_bayar}")

bayar = float(input("Masukan jumlah uang: "))
kembalian = bayar - total_bayar

print(f"kembalian: Rp{kembalian}")

