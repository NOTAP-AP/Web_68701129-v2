import mysql.connector
from mysql.connector import Error

# *** ปรับค่านี้ให้ตรงกับสภาพแวดล้อมคุณ ***
DB_CONFIG = {
    'host': 'localhost',
    'database': 'db',
    'user': 'root',
    'password': ''
}

def get_connection():
    """สร้างการเชื่อมต่อกับฐานข้อมูล"""
    conn = mysql.connector.connect(**DB_CONFIG)
    return conn

# -------------------- เพิ่มข้อมูล --------------------
def insert_employees(std_id, first_name, last_name, phone_number ,departmen_name):
    conn = None
    try:
        conn = get_connection()
        cursor = conn.cursor()
        sql = "INSERT INTO employees (Std_id ,FirstName, LastName, PhoneNumber, Department) VALUES (%s, %s, %s)"
        cursor.execute(sql, (std_id, first_name, last_name, phone_number ,departmen_name))
        conn.commit()
    except Error as e:
        raise e
    finally:
        if conn and conn.is_connected():
            cursor.close()
            conn.close()

# -------------------- ดึงข้อมูลทั้งหมด --------------------
def fetch_all_employees():
    conn = None
    try:
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute("SELECT Std_id, FirstName, LastName, PhoneNumber, Departmen FROM student")
        rows = cursor.fetchall()
        return rows
    except Error as e:
        raise e
    finally:
        if conn and conn.is_connected():
            cursor.close()
            conn.close()

# -------------------- ค้นหาข้อมูล --------------------
def search_employees(stu_id=None, firstname=None, lastname=None, phone=None, departmenname=None):
    """
    ค้นหาตาม firstname/lastname/phone (partial match)
    หากพารามิเตอร์เป็น empty string หรือ None จะไม่ใช้
    """
    conn = None
    try:
        conn = get_connection()
        cursor = conn.cursor()
        sql = "SELECT Stu_ID, FirstName, LastName, PhoneNumber, Departmenname FROM student WHERE 1=1"
        params = []

        if stu_id:
            sql += "AND Stu_id LIKE %s "
            params.append('%' + stu_id + '%')
        if firstname:
            sql += " AND FirstName LIKE %s"
            params.append('%' + firstname + '%')
        if lastname:
            sql += " AND LastName LIKE %s"
            params.append('%' + lastname + '%')
        if phone:
            sql += " AND PhoneNumber LIKE %s"
            params.append('%' + phone + '%')
        if departmenname:
            sql += " AND Departmenname LIKE %s"
            params.append('%' + departmenname + '%')

        cursor.execute(sql, tuple(params))
        rows = cursor.fetchall()
        return rows
    except Error as e:
        raise e
    finally:
        if conn and conn.is_connected():
            cursor.close()
            conn.close()

# -------------------- แก้ไขข้อมูล --------------------
def update_employee(std_id, first_name, last_name, phone_number ,departmen_name):
    conn = None
    try:
        conn = get_connection()
        cursor = conn.cursor()
        sql = "UPDATE student SET FirstName=%s, LastName=%s, PhoneNumber=%s WHERE StudentID=%s"
        cursor.execute(sql, (first_name, last_name, phone_number, std_id))
        conn.commit()
    except Error as e:
        raise e
    finally:
        if conn and conn.is_connected():
            cursor.close()
            conn.close()

# -------------------- ลบข้อมูล --------------------
def delete_employee(emp_id):
    conn = None
    try:
        conn = get_connection()
        cursor = conn.cursor()
        sql = "DELETE FROM employees WHERE StudentID=%s"
        cursor.execute(sql, (emp_id,))
        conn.commit()
    except Error as e:
        raise e
    finally:
        if conn and conn.is_connected():
            cursor.close()
            conn.close()
