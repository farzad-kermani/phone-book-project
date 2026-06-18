import sqlite3
from sqlite3 import Error

try:
    connection = sqlite3.connect("PhonebookDB.db")
except Error as e:
    print(f"The error '{e}' occurred")

cursor = connection.cursor()

sql = """
CREATE TABLE tblPhonebook (
    PID       INTEGER    PRIMARY KEY
                         AUTOINCREMENT,
    pname     TEXT (10),
    plastname TEXT (30)  NOT NULL,
    tell      TEXT (15)  NOT NULL,
    cell      TEXT (15)  NOT NULL,
    addr      TEXT (200) 
);
"""
cursor.execute(sql)
connection.commit()
connection.close()
