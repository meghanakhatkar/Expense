import mysql.connector

def get_connection():
    return mysql.connector.connect(
        host="localhost",         # Your MySQL host
        user="root",              # Your MySQL username
        password="megha@060503#", # Your MySQL password
        database="cash_caddy"     # Database name
    )
