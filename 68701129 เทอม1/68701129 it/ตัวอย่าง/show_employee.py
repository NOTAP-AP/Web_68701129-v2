
import mysql.connector
from mysql.connector import Error

try:
    # สร้างการเชื่อมต่อไปยังฐานข้อมูล
    connection = mysql.connector.connect(
        host='localhost',        # ชื่อโฮสต์ (เช่น 'localhost')
        database='company', # ชื่อฐานข้อมูลที่ต้องการใช้
        user='root',     # ชื่อผู้ใช้งานฐานข้อมูล
        password=''  # รหัสผ่านของผู้ใช้งาน
    )

    if connection.is_connected():
        # ตรวจสอบว่าการเชื่อมต่อสำเร็จ
        db_info = connection.get_server_info()
        print("Connected to MySQL Server version ", db_info)

        # สร้างตัวชี้เพื่อใช้รันคำสั่ง SQL
        cursor = connection.cursor()

        # รันคำสั่ง SQL ตัวอย่างเพื่อดึงข้อมูลจากตาราง
        cursor.execute("SELECT * FROM employees")  # แทนที่ 'your_table' ด้วยชื่อตารางของคุณ
        records = cursor.fetchall()

        print("Total number of rows in table: ", cursor.rowcount)

        # แสดงข้อมูลที่ได้
        for row in records:
            print(row)

except Error as e:
    print("Error while connecting to MySQL", e)
finally:
    if (connection.is_connected()):
        cursor.close()
        connection.close()
        print("MySQL connection is closed")

