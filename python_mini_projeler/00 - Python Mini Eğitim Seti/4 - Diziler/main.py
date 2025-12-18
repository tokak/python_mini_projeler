# Dizi içindeki kelimelerden 5 harften uzun olanları listeler
kelimeler = ["python", "kod", "mühendis", "veri", "algoritma"]

for kelime in kelimeler:
    if len(kelime) > 5:
        print(kelime)
