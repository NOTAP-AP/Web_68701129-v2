import mysql.connector
from mysql.connector import Error

# *** ปรับค่านี้ให้ตรงกับสภาพแวดล้อมคุณ ***
DB_CONFIG = {
    'host': 'localhost',
    'database': 'company',
    'user': 'root',
    'password': ''
}

def get_connection():
    """สร้างการเชื่อมต่อกับฐานข้อมูล"""
    conn = mysql.connector.connect(**DB_CONFIG)
    return conn

# -------------------- เพิ่มข้อมูล --------------------
def insert_employees(first_name, last_name, phone_number):
    conn = None
    try:
        conn = get_connection()
        cursor = conn.cursor()
        sql = "INSERT INTO employees (FirstName, LastName, PhoneNumber) VALUES (%s, %s, %s)"
        cursor.execute(sql, (first_name, last_name, phone_number))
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
        cursor.execute("SELECT EmployeeID, FirstName, LastName, PhoneNumber FROM employees")
        rows = cursor.fetchall()
        return rows
    except Error as e:
        raise e
    finally:
        if conn and conn.is_connected():
            cursor.close()
            conn.close()

# -------------------- ค้นหาข้อมูล --------------------
def search_employees(firstname=None, lastname=None, phone=None):
    """
    ค้นหาตาม firstname/lastname/phone (partial match)
    หากพารามิเตอร์เป็น empty string หรือ None จะไม่ใช้
    """
    conn = None
    try:
        conn = get_connection()
        cursor = conn.cursor()
        sql = "SELECT EmployeeID, FirstName, LastName, PhoneNumber FROM employees WHERE 1=1"
        params = []

        if firstname:
            sql += " AND FirstName LIKE %s"
            params.append('%' + firstname + '%')
        if lastname:
            sql += " AND LastName LIKE %s"
            params.append('%' + lastname + '%')
        if phone:
            sql += " AND PhoneNumber LIKE %s"
            params.append('%' + phone + '%')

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
def update_employee(emp_id, first_name, last_name, phone_number):
    conn = None
    try:
        conn = get_connection()
        cursor = conn.cursor()
        sql = "UPDATE employees SET FirstName=%s, LastName=%s, PhoneNumber=%s WHERE EmployeeID=%s"
        cursor.execute(sql, (first_name, last_name, phone_number, emp_id))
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
        sql = "DELETE FROM employees WHERE EmployeeID=%s"
        cursor.execute(sql, (emp_id,))
        conn.commit()
    except Error as e:
        raise e
    finally:
        if conn and conn.is_connected():
            cursor.close()
            conn.close()
