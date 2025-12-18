# Rastgele iki sayı üretip kullanıcıya çarpım sorusu sorar
import random

while True:
    a = random.randint(1, 10)
    b = random.randint(1, 10)

    cevap = input(f"{a} x {b} = (çıkmak için 0): ")

    if cevap == "0":
        break

    if int(cevap) == a * b:
        print("Doğru")
    else:
        print("Yanlış, doğru cevap:", a * b)
