# MongoDB kullanarak basit öğrenci kayıt ve listeleme işlemi yapar

from pymongo import MongoClient

# MongoDB bağlantısı
client = MongoClient("mongodb://localhost:27017/")
db = client["okul_db"]
ogrenciler = db["ogrenciler"]

while True:
    print("\n1- Öğrenci Ekle")
    print("2- Öğrencileri Listele")
    print("3- Çıkış")

    secim = input("Seçiminiz: ")

    if secim == "1":
        ad = input("Öğrenci Adı: ")
        soyad = input("Öğrenci Soyadı: ")
        numara = input("Öğrenci Numarası: ")

        ogrenci = {
            "ad": ad,
            "soyad": soyad,
            "numara": numara
        }

        ogrenciler.insert_one(ogrenci)
        print("Öğrenci kaydedildi")

    elif secim == "2":
        print("\nKayıtlı Öğrenciler:")
        for ogr in ogrenciler.find():
            print(ogr["ad"], ogr["soyad"], "-", ogr["numara"])

    elif secim == "3":
        print("Programdan çıkıldı")
        break

    else:
        print("Hatalı seçim")
