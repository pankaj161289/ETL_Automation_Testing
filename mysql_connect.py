import mysql.connectorp

try:
    conn = mysql.connector.connect(
        host="localhost",
        port="3306",
        user="etl_user1",
        password="Strong@123",
        database="sqlbootcamp_pt"
    )

    if conn.is_connected():
        print("✅ Connected to MySQL")

except mysql.connector.Error as e:
    print("❌ Error:", e)

finally:
    if 'conn' in locals() and conn.is_connected():
        conn.close()
        print("🔌 Connection closed")


# cursor = conn.cursor()

# cursor.execute("SELECT * FROM customer1 LIMIT 5")
# rows = cursor.fetchall()

# for row in rows:
#     print(row)

# cursor.close()
# conn.close()
