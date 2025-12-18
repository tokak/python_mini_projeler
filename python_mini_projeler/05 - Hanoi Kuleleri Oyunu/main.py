# Hanoi Kuleleri Oyunu:
# Amaç, farklı boyutlardaki diskleri kurallara uyarak kaynak çubuktan hedef çubuğa taşımaktır.
# Kurallar: Aynı anda tek disk taşınır, büyük disk küçük diskin üstüne konamaz.
# Bu problem recursive (özyinelemeli) algoritma mantığını öğretir.

def hanoi(disk_sayisi, kaynak, hedef, yardimci):
    if disk_sayisi == 1:
        print(f"1. diski {kaynak} çubuğundan {hedef} çubuğuna taşı")
    else:
        hanoi(disk_sayisi - 1, kaynak, yardimci, hedef)
        print(f"{disk_sayisi}. diski {kaynak} çubuğundan {hedef} çubuğuna taşı")
        hanoi(disk_sayisi - 1, yardimci, hedef, kaynak)

disk = int(input("Disk sayısını giriniz: "))
hanoi(disk, "A", "C", "B")
