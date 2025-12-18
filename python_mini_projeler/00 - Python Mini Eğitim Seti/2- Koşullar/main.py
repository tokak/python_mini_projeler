# Kullanıcıdan not al
notu = int(input("Notunuzu giriniz (0-100): "))

# Not aralıklarına göre karar ver
if notu >= 85:
    print("Not: AA")
elif notu >= 70:
    print("Not: BB")
elif notu >= 55:
    print("Not: CC")
else:
    print("Kaldınız")
