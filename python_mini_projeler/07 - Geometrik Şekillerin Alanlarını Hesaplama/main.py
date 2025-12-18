# Geometrik şekillerin alanlarını hesaplayan basit program

print("1- Kare Alanı")
print("2- Dikdörtgen Alanı")
print("3- Daire Alanı")

secim = int(input("Hangi şeklin alanı hesaplanacak (1-2-3): "))

if secim == 1:
    kenar = float(input("Karenin kenar uzunluğu: "))
    alan = kenar * kenar
    print("Karenin alanı:", alan)

elif secim == 2:
    kisa = float(input("Dikdörtgenin kısa kenarı: "))
    uzun = float(input("Dikdörtgenin uzun kenarı: "))
    alan = kisa * uzun
    print("Dikdörtgenin alanı:", alan)

elif secim == 3:
    yari_cap = float(input("Dairenin yarıçapı: "))
    alan = 3.14 * yari_cap * yari_cap
    print("Dairenin alanı:", alan)

else:
    print("Hatalı seçim")
