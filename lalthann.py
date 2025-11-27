username_benar = "Itenas"
password_benar = "123"
percobaan = 0

while True:
    username = input("Masukan Username: ")
    password = input("Masukan Password: ")
    percobaan += 1

    if username == username_benar and password == password_benar:
        print("Login berhasil! Selamat datang,", username_benar)
        break
    else:
        print("Username atau password salah!")

        if percobaan == 3:
            print("Akun anda diblokir karena 3 kali salah memasukkan username atau password.")
            break
