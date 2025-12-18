# os modülü ile klasör oluşturma, dosya kontrolü ve dosya listeleme işlemleri

import os

# Çalışılan dizini ekrana yazdır
print("Bulunulan klasör:", os.getcwd())

# Yeni klasör oluştur (varsa hata vermez)
klasor_adi = "ornek_klasor"
if not os.path.exists(klasor_adi):
    os.mkdir(klasor_adi)
    print("Klasör oluşturuldu:", klasor_adi)
else:
    print("Klasör zaten var")

# Dosya var mı kontrol eder
dosya_adi = "test.txt"
if os.path.exists(dosya_adi):
    print("Dosya mevcut:", dosya_adi)
else:
    print("Dosya bulunamadı")

# Bulunulan klasördeki dosyaları listeler
print("\nKlasördeki dosyalar:")
for eleman in os.listdir():
    print(eleman)
