# Girilen sayının asal olup olmadığını kontrol eder

sayi = int(input("Sayı giriniz: "))

asal = True

if sayi <= 1:
    asal = False
else:
    for i in range(2, sayi):
        if sayi % i == 0:
            asal = False
            break

if asal:
    print("Asal sayıdır")
else:
    print("Asal sayı değildir")
