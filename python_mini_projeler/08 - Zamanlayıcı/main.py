# Girilen saniye kadar geri sayım yapan basit zamanlayıcı

import time

sure = int(input("Süreyi saniye cinsinden giriniz: "))

while sure > 0:
    print("Kalan süre:", sure, "saniye")
    time.sleep(1)
    sure -= 1

print("Süre doldu")
