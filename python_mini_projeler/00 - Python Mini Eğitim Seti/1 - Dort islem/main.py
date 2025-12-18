# Kullanıcıdan birinci sayıyı al (string gelir, float'a çeviriyoruz)
sayi1 = float(input("Birinci sayıyı giriniz: "))

# Kullanıcıdan ikinci sayıyı al
sayi2 = float(input("İkinci sayıyı giriniz: "))

# Toplama işlemi
toplama = sayi1 + sayi2

# Çıkarma işlemi
cikarma = sayi1 - sayi2

# Çarpma işlemi
carpma = sayi1 * sayi2

# Bölme işlemi (0'a bölme kontrolü yapılır)
if sayi2 != 0:
    bolme = sayi1 / sayi2
else:
    bolme = "Tanımsız (sıfıra bölme hatası)"

# Sonuçları ekrana yazdır
print("Toplama Sonucu:", toplama)
print("Çıkarma Sonucu:", cikarma)
print("Çarpma Sonucu:", carpma)
print("Bölme Sonucu:", bolme)
