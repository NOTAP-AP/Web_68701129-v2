
import mysql.connector
from mysql.connector import Error
# นำเข้าโมดูลจาก my_module
import select_employee as show


def insert_employee(std_id ,first_name, last_name, phone_number, department_name):
    try:
        # สร้างการเชื่อมต่อกับฐานข้อมูล
        connection = mysql.connector.connect(
            host='localhost',        # ชื่อโฮสต์ (เช่น 'localhost')
            database='db',       # ชื่อฐานข้อมูลที่สร้างไว้
            user='root',     # ชื่อผู้ใช้งานฐานข้อมูล
            password=''  # รหัสผ่านของผู้ใช้งาน
        )

        if connection.is_connected():
            # เตรียมคำสั่ง SQL สำหรับเพิ่มข้อมูล
            sql_insert_query = """
            INSERT INTO employees (Std_id ,FirstName, LastName, PhoneNumber, Department)
            VALUES (%s, %s, %s)
            """
            # กำหนดค่าที่จะเพิ่มเข้าไปในตาราง
            cursor = connection.cursor()
            cursor.execute(sql_insert_query, (std_id, first_name, last_name, phone_number ))
            connection.commit()  # บันทึกการเปลี่ยนแปลง

            print("Employee added successfully!")

    except Error as e:
        print("Error while connecting to MySQL", e)

    finally:
        # ปิดการเชื่อมต่อ
        if (connection.is_connected()):
            cursor.close()
            connection.close()
            print("MySQL connection is closed")

# รับข้อมูลพนักงานจากผู้ใช้งาน
std_id = input("Enter Studen Number: ")
first_name = input("Enter First Name: ")
last_name = input("Enter Last Name: ")
phone_number = input("Enter Phone Number: ")
departmen_name = input("Enter Department: ")

# เรียกฟังก์ชันเพื่อเพิ่มข้อมูลลงในฐานข้อมูล
insert_employee(std_id, first_name, last_name, phone_number, departmen_name )
print(" ")
print("----------Show Data-----------")
# เรียกฟังก์ชันเพื่อดึงข้อมูลพนักงาน
show.fetch_employee_names()
