import mysql.connector
from mysql.connector import Error
import tkinter as tk
from tkinter import messagebox, ttk
from tkinter import font as tkFont


# -------------------- Database Insert --------------------
def insert_employee(first_name, last_name, phone_number):
    try:
        connection = mysql.connector.connect(
            host='localhost',
            database='company',
            user='root',
            password=''
        )

        if connection.is_connected():
            sql_insert_query = """
                INSERT INTO employees (FirstName, LastName, PhoneNumber)
                VALUES (%s, %s, %s)
            """

            cursor = connection.cursor()
            cursor.execute(sql_insert_query, (first_name, last_name, phone_number))
            connection.commit()

            messagebox.showinfo("Success", "เพิ่มข้อมูลพนักงานสำเร็จแล้ว!")

    except Error as e:
        messagebox.showerror("Database Error", f"Error: {e}")

    finally:
        if connection.is_connected():
            cursor.close()
            connection.close()


# -------------------- Show Employees in Treeview --------------------
def show_employees_window():
    win = tk.Toplevel(root)
    win.title("รายการพนักงาน")
    win.geometry("800x450")   # เพิ่มขนาดหน้าต่าง

    tree_font = tkFont.Font(family="TH Sarabun New", size=16)

    # สร้างตาราง
    columns = ("id", "first", "last", "phone")
    tree = ttk.Treeview(win, columns=columns, show="headings")
    tree.pack(fill=tk.BOTH, expand=True)

    # ตั้งหัวตาราง
    tree.heading("id", text="รหัส")
    tree.heading("first", text="ชื่อ")
    tree.heading("last", text="นามสกุล")
    tree.heading("phone", text="เบอร์โทร")

    tree.column("id", width=80, anchor="center")
    tree.column("first", width=180)
    tree.column("last", width=180)
    tree.column("phone", width=180)

    # ตั้งฟอนต์ในตาราง
    tree.tag_configure("font", font=tree_font)

    # โหลดข้อมูลจากฐานข้อมูล
    try:
        connection = mysql.connector.connect(
            host='localhost',
            database='company',
            user='root',
            password=''
        )
        cursor = connection.cursor()
        cursor.execute("SELECT EmployeeID, FirstName, LastName, PhoneNumber FROM employees")
        rows = cursor.fetchall()

        for row in rows:
            tree.insert("", tk.END, values=row, tags=("font",))

    except Error as e:
        messagebox.showerror("Database Error", f"Error loading data: {e}")

    finally:
        if connection.is_connected():
            cursor.close()
            connection.close()


# -------------------- GUI Main Window --------------------
def add_employee():
    first = entry_first.get()
    last = entry_last.get()
    phone = entry_phone.get()

    if first == "" or last == "" or phone == "":
        messagebox.showwarning("Warning", "กรุณากรอกข้อมูลให้ครบถ้วน!")
        return

    insert_employee(first, last, phone)

    entry_first.delete(0, tk.END)
    entry_last.delete(0, tk.END)
    entry_phone.delete(0, tk.END)


# -------------------- Main Window UI --------------------
root = tk.Tk()
root.title("ระบบจัดการข้อมูลพนักงาน")

# ขยายขนาดหน้าจอหลัก
root.geometry("500x450")

# กำหนดฟอนต์หลัก
main_font = ("TH Sarabun New", 16)

label_title = tk.Label(root, text="เพิ่มข้อมูลพนักงาน", font=("TH Sarabun New", 20))
label_title.pack(pady=15)

# First Name
tk.Label(root, text="ชื่อ:", font=main_font).pack()
entry_first = tk.Entry(root, width=35, font=main_font)
entry_first.pack()

# Last Name
tk.Label(root, text="นามสกุล:", font=main_font).pack()
entry_last = tk.Entry(root, width=35, font=main_font)
entry_last.pack()

# Phone Number
tk.Label(root, text="เบอร์โทร:", font=main_font).pack()
entry_phone = tk.Entry(root, width=35, font=main_font)
entry_phone.pack()

# Buttons
btn_add = tk.Button(root, text="เพิ่มพนักงาน", command=add_employee,
                    width=20, bg="#4CAF50", fg="white", font=main_font)
btn_add.pack(pady=10)

btn_show = tk.Button(root, text="แสดงรายชื่อพนักงาน",
                     command=show_employees_window, width=20, font=main_font)
btn_show.pack(pady=5)

root.mainloop()
