# Fungsi untuk menghitung besar diskon
def hitung_diskon(total):
    if total >= 500000:
        return total * 0.10  # diskon 10%
    elif total >= 300000:
        return total * 0.05  # diskon 5%
    else:
        return 0  # tidak ada diskon

# Fungsi untuk menghitung total bayar setelah diskon
def hitung_total_bayar(total):
    diskon = hitung_diskon(total)
    total_bayar = total - diskon
    return total_bayar

# Program utama
total_belanja = float(input("Masukkan total belanja Anda (Rp): "))
total_bayar = hitung_total_bayar(total_belanja)

print(f"Total belanja: Rp{total_belanja:,.0f}")
print(f"Diskon: Rp{hitung_diskon(total_belanja):,.0f}")
print(f"Total yang harus dibayar: Rp{total_bayar:,.0f}")
