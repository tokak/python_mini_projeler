# SQLite veritabanına öğrenci ekler ve listeler

import sqlite3

conn = sqlite3.connect("okul.db")
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS ogrenciler (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    ad TEXT,
    soyad TEXT
)
""")

cursor.execute("INSERT INTO ogrenciler (ad, soyad) VALUES (?, ?)", ("Ali", "Yılmaz"))
conn.commit()

for ogr in cursor.execute("SELECT * FROM ogrenciler"):
    print(ogr)

conn.close()
