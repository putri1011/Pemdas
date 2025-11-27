print ("----Pendapatan Toko Roti Manis Pagi selama 6 hari----")
 
harga = 8000
penjualan = 30
total =   0

for i in range (1,7):
	print (f"penjualan hari ke :{i} adalah {penjualan}")
	pendapatan = harga * penjualan
	print (f"pendapatan selama setiap hari:{pendapatan}")
	penjualan = penjualan + 4
	total = total +pendapatan
print (f"pendapatan total adalah {total}")