import mysql.connector

def connect_db():
    db = mysql.connector.connect(
        host="localhost",
        user="root",       # change if needed
        password="",       # your MySQL password
        database="billing"
    )
    return db