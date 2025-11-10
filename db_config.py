import mysql.connector

def get_connection():
    try:
        conn = mysql.connector.connect(
            host="localhost",
            user="root",            # your MySQL username
            password="root",   # your MySQL password
            database="inventory_db"
        )
        return conn
    except mysql.connector.Error as e:
        print("❌ Error connecting:", e)
        return None
