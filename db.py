import mysql.connector

def get_connection():
    return mysql.connector.connect(
        host = "localhost",
        user = "root",
        password = "Ari21hant05@",
        database = "student_db"
    )
