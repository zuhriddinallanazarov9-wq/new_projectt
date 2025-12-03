# import sqlite3
#
# db = sqlite3.connect("lesson.db")
# cursor = db.cursor()




# cursor.execute('''
# CREATE TABLE IF NOT EXISTS user(
# id INTEGER PRIMARY KEY AUTOINCREMENT,
# name TEXT,
# last_name TEXT,
# age INTEGER
# )
# ''')


# cursor.execute('''
# INSERT INTO user(name, last_name, age)
# VALUES
# ("Zuxriddin", "Allanazarov", 14),
# ("Anvarjon", "Odiljonov", 16)
# ''')

# db.commit()
# db.close()

#
# import sqlite3
#
# db = sqlite3.connect("moshina.db")
# cursor = db.cursor()
#
# cursor.execute('''
# CREATE TABLE IF NOT EXISTS moshina(
# id INTEGER PRIMARY KEY AUTOINCREMENT,
# nomi TEXT,
# marka TEXT,
# rang TEXT,
# yil INTEGER
# )
# ''')

# cursor.execute('''
# INSERT INTO moshina(nomi, marka, rang, yil)
# VALUES
# ("MALIBU", "GM", "qora", '2023'),
# ("SPARK", "GM", "oq", '2021'),
# ("NEXIA 3", "GM", "oq", '2022')
# ''')

# db.commit()
# db.close()Z


import sqlite3

conn = sqlite3.connect("maktab.db")
coursor  = conn.cursor()

coursor.execute("""
CREATE TABLE IF NOT EXISTS oquvchilar(
id INTEGER PRIMARY KEY AUTOINCREMENT,
ism TEXT,
yosh INTEGER,
sinf TEXT,
baxo REAL
)
""")

oquvchilar = [
    ('Zuxriddin', 14, '8b', 4),
    ('muhamadali', 14, '8b', 4)
]

coursor.executemany("INSERT INTO oquvchilar (ism, yosh, sinf, baxo) VALUES (?, ?, ?, ?)", oquvchilar)

coursor.execute("SELECT * FROM oquvchilar WHERE yosh > 15")
for row in coursor.fetchall():

coursor.execute("SELECT COUNT(*), AVG(baxo), MAX(baxo), MIN(baxo)")

coursor.execute("UPDATE oquvchilar SET baxo = 5 WHERE ism ='Zuxriddin'")

coursor.execute("DELETE FROM oquvchilar WHERE baxo < 5.0")

coursor.execute("SELECT * FROM oquvchilar WHERE ism LIKE 'Z%'")

conn.commit()


















