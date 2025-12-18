# Öğrenci notlarını tutar ve geçen öğrencileri listeler
class Sinif:
    def __init__(self, notlar):
        self.notlar = notlar

    def gecenleri_yazdir(self):
        for notu in self.notlar:
            if notu >= 55:
                print("Geçti:", notu)


sinif = Sinif([40, 65, 80, 50, 90])
sinif.gecenleri_yazdir()
