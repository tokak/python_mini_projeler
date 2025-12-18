# Kullanıcıdan iki sayı alıp büyük ve küçük olanı bulma
sayi1 = int(input("Birinci sayıyı giriniz: "))
sayi2 = int(input("İkinci sayıyı giriniz: "))

if sayi1 > sayi2:
    print("En büyük sayı:", sayi1)
    print("En küçük sayı:", sayi2)
elif sayi2 > sayi1:
    print("En büyük sayı:", sayi2)
    print("En küçük sayı:", sayi1)
else:
    print("İki sayı eşittir")