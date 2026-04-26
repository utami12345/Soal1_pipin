total = 0
jumlah_genap = 0
jumlah_ganjil = 0

while True:
    try:
        angka = int(input("Masukkan bilangan bulat: "))
    except ValueError:
        print("Input harus berupa angka!")
        continue

    if angka > 0:
        print("Bilangan positif")
    elif angka < 0:
        print("Bilangan negatif")
    else:
        print("Bilangan nol")

    if angka % 2 == 0:
        print("Bilangan genap")
        jumlah_genap += 1
    else:
        print("Bilangan ganjil")
        jumlah_ganjil += 1

    total += 1

    ulang = input("Ingin input lagi? (y/n): ").lower()
    if ulang != 'y':
        break

print("\n RINGKASAN ")
print("Jumlah bilangan:", total)
print("Jumlah bilangan genap:", jumlah_genap)
print("Jumlah bilangan ganjil:", jumlah_ganjil)