import os
from tkinter import Tk, Label, Entry, Button, messagebox, END
from tkinter import ttk
from openpyxl import Workbook, load_workbook
#-----------------
# PDF + Font Thai
from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont

# Register Thai Font
pdfmetrics.registerFont(TTFont("THSarabunNew","C:\\Windows\\Fonts\\THSarabunNew.ttf"))
#--------------
# ชื่อไฟล์ Excel
filename = "student_data.xlsx"

# 🔹 สร้างไฟล์ Excel ถ้าไม่มี
if not os.path.exists(filename):
    wb = Workbook()
    ws = wb.active
    ws.title = "Students"
    ws.append(["รหัสนักศึกษา", "ชื่อนักศึกษา", "สาขา", "ชั้นปี","เบอร์โทรศัพท์"])
    wb.save(filename)

# 🔹 โหลดไฟล์ Excel
wb = load_workbook(filename)
ws = wb.active

# 🔹 ฟังก์ชันโหลดข้อมูลในตาราง
def load_data(search_id=None):
    for row in tree.get_children():
        tree.delete(row)
    for row_data in ws.iter_rows(min_row=2, values_only=True):
        if search_id:
            if str(row_data[0]) == search_id:
                tree.insert("", END, values=row_data)
        else:
            tree.insert("", END, values=row_data)

# 🔹 ฟังก์ชันบันทึกข้อมูล
def add_student():
    student_id = entry_id.get().strip()
    name = entry_name.get().strip()
    major = entry_major.get().strip()
    year = entry_year.get().strip()
    phone = entry_phone.get().strip()

    if not student_id or not name or not major or not year or not phone:
        messagebox.showwarning("ข้อมูลไม่ครบ", "กรุณากรอกข้อมูลให้ครบทุกช่อง")
        return

    # ตรวจสอบรหัสซ้ำ
    for row in ws.iter_rows(min_row=2, values_only=True):
        if str(row[0]) == student_id:
            messagebox.showwarning("รหัสซ้ำ", "รหัสนักศึกษานี้มีอยู่แล้ว")
            return

    ws.append([student_id, name, major, year,phone])
    wb.save(filename)
    messagebox.showinfo("สำเร็จ", f"บันทึกข้อมูลนักศึกษา {name} เรียบร้อยแล้ว ✅")
    clear_entries()
    load_data()

# 🔹 ฟังก์ชันล้างช่องกรอก
def clear_entries():
    entry_id.delete(0, END)
    entry_name.delete(0, END)
    entry_major.delete(0, END)
    entry_year.delete(0, END)
    entry_phone.delete(0, END)

# 🔹 ฟังก์ชันเลือกข้อมูลในตาราง
def select_student(event):
    selected = tree.focus()
    if selected:
        values = tree.item(selected, "values")
        entry_id.delete(0, END)
        entry_id.insert(0, values[0])
        entry_name.delete(0, END)
        entry_name.insert(0, values[1])
        entry_major.delete(0, END)
        entry_major.insert(0, values[2])
        entry_year.delete(0, END)
        entry_year.insert(0, values[3])
        entry_phone.delete(0, END)
        entry_phone.insert(0, values[4])

# 🔹 ฟังก์ชันแก้ไขข้อมูล
def edit_student():
    selected = tree.focus()
    if not selected:
        messagebox.showwarning("เลือกข้อมูล", "กรุณาเลือกนักศึกษาที่ต้องการแก้ไขจากตาราง")
        return

    row_values = tree.item(selected, "values")
    for idx, row in enumerate(ws.iter_rows(min_row=2, values_only=False), start=2):
        if str(row[0].value) == row_values[0]:
            ws[f"B{idx}"].value = entry_name.get().strip() or row[1].value
            ws[f"C{idx}"].value = entry_major.get().strip() or row[2].value
            ws[f"D{idx}"].value = entry_year.get().strip() or row[3].value
            ws[f"E{idx}"].value = entry_phone.get().strip() or row[4].value
            wb.save(filename)
            messagebox.showinfo("สำเร็จ", "แก้ไขข้อมูลเรียบร้อยแล้ว ✅")
            load_data()
            clear_entries()
            return

# 🔹 ฟังก์ชันลบข้อมูล
def delete_student():
    selected = tree.focus()
    if not selected:
        messagebox.showwarning("เลือกข้อมูล", "กรุณาเลือกนักศึกษาที่ต้องการลบจากตาราง")
        return

    confirm = messagebox.askyesno("ยืนยัน", "ต้องการลบข้อมูลนักศึกษานี้หรือไม่?")
    if confirm:
        row_values = tree.item(selected, "values")
        for idx, row in enumerate(ws.iter_rows(min_row=2, values_only=False), start=2):
            if str(row[0].value) == row_values[0]:
                ws.delete_rows(idx)
                wb.save(filename)
                messagebox.showinfo("สำเร็จ", "ลบข้อมูลเรียบร้อยแล้ว ✅")
                load_data()
                clear_entries()
                return

# 🔹 ฟังก์ชันค้นหาข้อมูล
def search_student():
    search_id = entry_id.get().strip()
    if not search_id:
        messagebox.showwarning("กรอกข้อมูล", "กรุณากรอกรหัสนักศึกษาที่ต้องการค้นหา")
        return
    load_data(search_id)

# Export PDF All---------------------
def export_pdf():
    pdf_file = "student_report.pdf"
    c = canvas.Canvas(pdf_file,pagesize=A4)
    width,height = A4
    y=height-50

    c.setFont("THSarabunNew",28)
    c.drawString(50,y,"รายงานข้อมูลนักศึกษา")
    y-=40

    c.setFont("THSarabunNew",20)
    c.drawString(50,y,"รหัส")
    c.drawString(150,y,"ชื่อ")
    c.drawString(300,y,"สาขา")
    c.drawString(450,y,"ชั้นปี")
    c.drawString(550,y,"เบอร์โทรศัพท์")
    y-=25
    c.line(50,y,550,y)
    y-=25

    for r in ws.iter_rows(min_row=2,values_only=True):
        c.drawString(50,y,str(r[0]))
        c.drawString(150,y,str(r[1]))
        c.drawString(300,y,str(r[2]))
        c.drawString(450,y,str(r[3]))
        c.drawString(550,y,str(r[4]))
        y-=25
        if y<50:
            c.showPage()
            y=height-50
            c.setFont("THSarabunNew",20)

    c.save()
    messagebox.showinfo("สำเร็จ","สร้าง PDF ทั้งหมดเรียบร้อย ✅")

# Export Selected Row
def export_pdf():
    pdf_file = "student_report.pdf"
    c = canvas.Canvas(pdf_file,pagesize=A4)
    width,height = A4
    y=height-50

    c.setFont("THSarabunNew",28)
    c.drawString(50,y,"รายงานข้อมูลนักศึกษา")
    y-=50

    c.setFont("THSarabunNew",18)
    c.drawString(50,y,"รหัส")
    c.drawString(150,y,"ชื่อ")
    c.drawString(250,y,"สาขา")
    c.drawString(360,y,"ชั้นปี")
    c.drawString(430,y,"เบอร์โทรศัพท์")
    y-=25
    c.line(50,y,500,y)
    y-=25

    for r in ws.iter_rows(min_row=2,values_only=True):
        c.drawString(50,y,str(r[0]))
        c.drawString(150,y,str(r[1]))
        c.drawString(250,y,str(r[2]))
        c.drawString(360,y,str(r[3]))
        c.drawString(430,y,str(r[4]))
        y-=25
        if y<50:
            c.showPage()
            y=height-50
            c.setFont("THSarabunNew",20)

    c.save()
    messagebox.showinfo("สำเร็จ","สร้าง PDF ทั้งหมดเรียบร้อย ✅")

    # เปิด PDF เลย
    os.startfile(pdf_file)   # <<==== สำคัญ


def export_selected_pdf():
    selected = tree.focus()
    if not selected:
        messagebox.showwarning("เลือกข้อมูล","เลือกนักศึกษาก่อน")
        return

    v = tree.item(selected,"values")
    pdf_file = f"student_{v[0]}.pdf"
    c = canvas.Canvas(pdf_file,pagesize=A4)
    width,height = A4

    y = height-80
    c.setFont("THSarabunNew",28)
    c.drawString(50,y,"ข้อมูลนักศึกษา")
    y-=40

    c.setFont("THSarabunNew",20)
    c.drawString(50,y,f"รหัสนักศึกษา : {v[0]}"); y-=30
    c.drawString(50,y,f"ชื่อ : {v[1]}"); y-=30
    c.drawString(50,y,f"สาขา : {v[2]}"); y-=30
    c.drawString(50,y,f"ชั้นปี : {v[3]}"); y-=30
    c.drawString(50,y,f"เบอร์โทรศัพท์ : {v[4]}"); y-=30

    c.save()
    messagebox.showinfo("สำเร็จ","Export นักศึกษา 1 คน เรียบร้อย ✅")

    # เปิด PDF เลย
    os.startfile(pdf_file)   # <<==== สำคัญ

#END PDF------------------------

# 🔹 สร้างหน้าต่าง GUI
root = Tk()
root.title("โปรแกรมจัดการนักศึกษา")
root.geometry("700x450")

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

Label(root, text="เบอร์โทรศัพท์:").place(x=20, y=130)
entry_phone = Entry(root)
entry_phone.place(x=150, y=130, width=200)

# ปุ่มควบคุม
Button(root, text="เพิ่มข้อมูล", command=add_student, bg="lightgreen").place(x=400, y=10, width=100)
Button(root, text="แก้ไขข้อมูล", command=edit_student, bg="lightgreen").place(x=400, y=50, width=100)
Button(root, text="ลบข้อมูล", command=delete_student, bg="lightgreen").place(x=400, y=90, width=100)
Button(root, text="ค้นหา", command=search_student, bg="lightgreen").place(x=520, y=10, width=100)
Button(root, text="แสดงทั้งหมด", command=lambda: load_data(), bg="lightgreen").place(x=520, y=50, width=100)
Button(root, text="ยกเลิก", command=clear_entries, bg="lightgreen").place(x=520, y=90, width=100)

Button(root,text="Export PDF ทั้งหมด",command=export_pdf,bg="lightblue").place(x=660,y=10,width=140)
Button(root,text="Export เฉพาะคน",command=export_selected_pdf,bg="lightblue").place(x=660,y=50,width=140)
#--------
# ตารางแสดงข้อมูล
columns = ("ID", "Name", "Major", "Year","phone")
tree = ttk.Treeview(root, columns=columns, show="headings")
for col in columns:
    tree.heading(col, text=col)
    tree.column(col, width=150)
tree.place(x=20, y=180, width=760, height=280)

# เลือกแถวเพื่อแก้ไข/ลบ
tree.bind("<Double-1>", select_student)

# โหลดข้อมูลนักศึกษาเดิม
load_data()

# เริ่มโปรแกรม GUI
root.mainloop()
