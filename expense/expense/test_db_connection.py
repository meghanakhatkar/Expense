from db import get_connection

try:
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT DATABASE();")
    db_name = cursor.fetchone()
    print(f"✅ Connected to database: {db_name[0]}")

    cursor.execute("SHOW TABLES;")
    tables = cursor.fetchall()
    print("📂 Tables:", [t[0] for t in tables])

except Exception as e:
    print("❌ Connection failed:", e)

finally:
    if conn.is_connected():
        cursor.close()
        conn.close()
