import os
from tkinter import Tk, Label, Entry, Button, messagebox, END
from tkinter import ttk
from openpyxl import Workbook, load_workbook

# ชื่อไฟล์ Excel
filename = "student_data.xlsx"

# 🔹 สร้างไฟล์ Excel ถ้าไม่มี
if not os.path.exists(filename):
    wb = Workbook()
    ws = wb.active
    ws.title = "Students"
    ws.append(["รหัสนักศึกษา", "ชื่อนักศึกษา", "สาขา", "ชั้นปี"])
    wb.save(filename)

# 🔹 โหลดไฟล์ Excel
wb = load_workbook(filename)
ws = wb.active

# 🔹 ฟังก์ชันแสดงข้อมูลในตาราง
def load_data():
    for row in tree.get_children():
        tree.delete(row)
    for row_data in ws.iter_rows(min_row=2, values_only=True):
        tree.insert("", END, values=row_data)

# 🔹 ฟังก์ชันบันทึกข้อมูล
def save_student():
    student_id = entry_id.get().strip()
    name = entry_name.get().strip()
    major = entry_major.get().strip()
    year = entry_year.get().strip()
    phone = entry_phone.get().strip()

    if not student_id or not name or not major or not year:
        messagebox.showwarning("ข้อมูลไม่ครบ", "กรุณากรอกข้อมูลให้ครบทุกช่อง")
        return

    # เพิ่มข้อมูลลง Excel
    ws.append([student_id, name, major, year])
    wb.save(filename)
    messagebox.showinfo("สำเร็จ", f"บันทึกข้อมูลนักศึกษา {name} เรียบร้อยแล้ว ✅")

    # ล้างช่องกรอกข้อมูล
    entry_id.delete(0, END)
    entry_name.delete(0, END)
    entry_major.delete(0, END)
    entry_year.delete(0, END)
    entry_phone.delete(0, END)

    # โหลดข้อมูลใหม่ในตาราง
    load_data()

# 🔹 สร้างหน้าต่าง GUI
root = Tk()
root.title("โปรแกรมบันทึกข้อมูลนักศึกษา")
root.geometry("600x400")

# ช่องกรอกข้อมูล
Label(root, text="รหัสนักศึกษา:").place(x=20, y=10)
entry_id = Entry(root)
entry_id.place(x=150, y=10, width=200)

Label(root, text="ชื่อนักศึกษา:").place(x=20, y=40)
entry_name = Entry(root)
entry_name.place(x=150, y=40, width=200)

Label(root, text="สาขา:").place(x=20, y=70)
entry_major = Entry(root)
entry_major.place(x=150, y=70, width=200)

Label(root, text="ชั้นปี:").place(x=20, y=100)
entry_year = Entry(root)
entry_year.place(x=150, y=100, width=200)

Label(root, text="เบอร์โทรศัพท์:").place(x=20, y=100)
entry_phone = Entry(root)
entry_phone.place(x=150, y=100, width=200)

# ปุ่มบันทึก
Button(root, text="บันทึกข้อมูล", command=save_student, bg="lightgreen").place(x=150, y=130, width=100)

# ตารางแสดงข้อมูลนักศึกษา
columns = ("ID", "Name", "Major", "Year")
tree = ttk.Treeview(root, columns=columns, show="headings")
for col in columns:
    tree.heading(col, text=col)
    tree.column(col, width=120)
tree.place(x=20, y=180, width=560, height=200)

# โหลดข้อมูลนักศึกษาที่มีอยู่
load_data()

# เริ่มโปรแกรม GUI
root.mainloop()

