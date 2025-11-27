harga = 25000
burger = 10
total = 0

for i in range (1, 6):
	pendapatan = burger * harga
	print(f"hari ke{i}:   {burger} burger terjual. pendapatan = Rp.{pendapatan: ,}")

	total = total + pendapatan
	burger += 2 
print(f"\ntotal pendapatan 5 hari: Rp.{pendapatan}")