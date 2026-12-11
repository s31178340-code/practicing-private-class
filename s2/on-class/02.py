import sqlite3

connect = sqlite3.connect(r"D:\Project\Classes\Private\MohammadAli\s2\on-class\my_site.db")
cursor = connect.cursor()

cursor.execute("create table products (name varchar(20),description text, price integer)")

connect.close()
