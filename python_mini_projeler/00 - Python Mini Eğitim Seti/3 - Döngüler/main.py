# Kullanıcı 0 girene kadar sürekli sayı alan program
while True:

    sayi = int(input("Bir sayı giriniz (çıkış için 0): "))

    if sayi == 0:
        print("Program sonlandırıldı")
        break

    if sayi % 2 == 0:
        print("Çift sayı girdiniz")
    else:
        print("Tek sayı girdiniz")
