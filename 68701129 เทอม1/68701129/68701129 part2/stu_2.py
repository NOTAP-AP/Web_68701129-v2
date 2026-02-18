import os
from tkinter import Tk, Label, Entry, Button, messagebox
from openpyxl import Workbook, load_workbook

# ชื่อไฟล์ Excel
filename = "student_data.xlsx"

# 🔹 สร้างไฟล์ Excel ถ้าไม่มี
if not os.path.exists(filename):
    wb = Workbook()
    ws = wb.active
    ws.title = "Students"
    ws.append(["รหัสนักศึกษา", "ชื่อนักศึกษา", "สาขา", "ชั้นปี","เบอร์โทรศัพท์"])
    wb.save(filename)
    print("สร้างไฟล์ใหม่เรียบร้อยแล้ว ✅")

# 🔹 โหลดไฟล์ Excel
wb = load_workbook(filename)
ws = wb.active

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
    entry_id.delete(0, "end")
    entry_name.delete(0, "end")
    entry_major.delete(0, "end")
    entry_year.delete(0, "end")
    entry_phone.delete(0, "end")

# 🔹 สร้างหน้าต่าง GUI
root = Tk()
root.title("โปรแกรมบันทึกข้อมูลนักศึกษา")
root.geometry("400x250")

# ป้ายและช่องกรอกข้อมูล
Label(root, text="รหัสนักศึกษา:").pack(pady=5)
entry_id = Entry(root)
entry_id.pack()

Label(root, text="ชื่อนักศึกษา:").pack(pady=5)
entry_name = Entry(root)
entry_name.pack()

Label(root, text="สาขา:").pack(pady=5)
entry_major = Entry(root)
entry_major.pack()

Label(root, text="ชั้นปี:").pack(pady=5)
entry_year = Entry(root)
entry_year.pack()

Label(root, text="เบอร์โทร:").pack(pady=5)
entry_phone = Entry(root)
entry_phone.pack()

# ปุ่มบันทึกข้อมูล
Button(root, text="บันทึกข้อมูล", command=save_student, bg="lightgreen").pack(pady=10)

# เริ่มโปรแกรม GUI
root.mainloop()

