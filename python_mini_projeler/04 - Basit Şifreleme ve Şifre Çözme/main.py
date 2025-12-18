
# Girilen metni harfleri kaydırarak şifreler ve geri çözme

def sifrele(metin, kaydir):
    sonuc = ""
    for harf in metin:
        if harf.isalpha():
            sonuc += chr(ord(harf) + kaydir)
        else:
            sonuc += harf
    return sonuc


def sifre_coz(metin, kaydir):
    sonuc = ""
    for harf in metin:
        if harf.isalpha():
            sonuc += chr(ord(harf) - kaydir)
        else:
            sonuc += harf
    return sonuc


metin = input("Metni giriniz: ")
kaydir = int(input("Kaydırma sayısı: "))

sifreli = sifrele(metin, kaydir)
print("Şifreli metin:", sifreli)

cozulmus = sifre_coz(sifreli, kaydir)
print("Çözülmüş metin:", cozulmus)
