# Metin dosyasını okuyup içeriğini ekrana yazdırma
with open("lorem.txt", "r", encoding="") as dosya:
    icerik = dosya.read()
    print(icerik)
