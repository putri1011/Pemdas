usia = int(input("Masukan usia: "))
gender = input("Masukan gender L/P: ")

if usia <18 and gender == "L":
	print("asupan air 1.6 liter")
elif usia <18 and gender == "P":
	pritn("asupan air 1.4 liter")
elif usia <= 64 and gender == "L":
	print("asupan air 2.5 liter")
elif usia <= 64 and gender == "P":
	print("asupan air 2.0 liter")
elif usia >= 65 and gender == "L":
	print("asupan air 2.0 liter")
else:
	print("asupan air 1.8 liter")