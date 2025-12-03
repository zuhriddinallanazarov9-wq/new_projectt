# import psycopg2
#
#
#
# conn = psycopg2.connect(
#     dbname="misol",
#     dbuser="postgres",
#     dbpassword="12345678"
# )
#
# cursor = conn.cursor()
#
# cursor.execute("""
# CREATE TABLE IF NOT EXISTS users(
# id SERIAL PRIMARY KEY,
# name VARCHAR(20),
# age INT
# )
# """)
#
# name = input("Ismingizni kiriting")
# age = int(input("yoshingizni kiriting"))
#
# cursor.execute(
#     "INSERT INTO users(name, age) VALUES (%s, %s)",
#     (name, age)
# )
#
# conn.commit()
#
# print("Malumotlar saqlandi")
#
# cursor.execute("SELECT * FROM users")
# data = cursor.fetchall()
#
# print("\n Bazadagi malumotlar:")
# for row in data:
#     print(f"ID {row[0]}, ism {row[1]}, Yosh: {row[2]}")
#
# cursor.close()
# conn.close()
# print("\n Ulanish yopildi.")




























