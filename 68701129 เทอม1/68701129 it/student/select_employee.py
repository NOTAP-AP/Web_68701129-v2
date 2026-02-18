
import mysql.connector
from mysql.connector import Error

def fetch_employee_names():
    try:
        # สร้างการเชื่อมต่อกับฐานข้อมูล
        connection = mysql.connector.connect(
            host='localhost',        # ชื่อโฮสต์ (เช่น 'localhost')
            database='db',       # ชื่อฐานข้อมูลที่สร้างไว้
            user='root',     # ชื่อผู้ใช้งานฐานข้อมูล
            password=''  # รหัสผ่านของผู้ใช้งาน
        )

        if connection.is_connected():
            # เตรียมคำสั่ง SQL สำหรับดึงข้อมูล
            sql_select_query = "SELECT Std_id, FirstName, LastName, PhoneNumber Department FROM employees"
            cursor = connection.cursor()
            cursor.execute(sql_select_query)
            records = cursor.fetchall()  # ดึงข้อมูลทั้งหมด

            print("Std_id Firstname  Lastname  PhoneNumber Department")
            for row in records:
                print(f"{row[0]} {row[1]} {row[2]} {row[3]} {row[4]}")

    except Error as e:
        print("Error while connecting to MySQL", e)

    finally:
        # ปิดการเชื่อมต่อ
        if (connection.is_connected()):
            cursor.close()
            connection.close()
            print("MySQL connection is closed")

# เรียกฟังก์ชันเพื่อดึงข้อมูลพนักงาน
# fetch_employee_names()

