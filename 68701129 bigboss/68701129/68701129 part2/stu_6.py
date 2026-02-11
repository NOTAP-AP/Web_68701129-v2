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
filename = "product_data.xlsx"

# 🔹 สร้างไฟล์ Excel ถ้าไม่มี
if not os.path.exists(filename):
    wb = Workbook()
    ws = wb.active
    ws.title = "product Python"
    ws.append(["รหัสสินค้า", "ชื่อสินค้า", "ราคา", "จำนวนของเหลือ"])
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
def add_product():
    product_id = entry_product.get().strip()
    name  = entry_name.get().strip()
    price = entry_price.get().strip()
    amount = entry_amount.get().strip()

    if not product_id or not name or not price or not amount :
        messagebox.showwarning("ข้อมูลไม่ครบ", "กรุณากรอกข้อมูลให้ครบทุกช่อง")
        return

    # ตรวจสอบรหัสซ้ำ
    for row in ws.iter_rows(min_row=2, values_only=True):
        if str(row[0]) == product_id:
            messagebox.showwarning("รหัสซ้ำ", "รหัสสินค้านี้มีอยู่แล้ว")
            return

    ws.append([product_id, name, price, amount])
    wb.save(filename)
    messagebox.showinfo("สำเร็จ", f"บันทึกข้อมูลสินค้า {name} เรียบร้อยแล้ว ✅")
    clear_entries()
    load_data()

# 🔹 ฟังก์ชันล้างช่องกรอก
def clear_entries():
    entry_product.delete(0, END)
    entry_name.delete(0, END)
    entry_price.delete(0, END)
    entry_amount.delete(0, END)

# 🔹 ฟังก์ชันเลือกข้อมูลในตาราง
def select_student(event):
    selected = tree.focus()
    if selected:
        values = tree.item(selected, "values")
        entry_product.delete(0, END)
        entry_product.insert(0, values[0])
        entry_name.delete(0, END)
        entry_name.insert(0, values[1])
        entry_price.delete(0, END)
        entry_price.insert(0, values[2])
        entry_amount.delete(0, END)
        entry_amount.insert(0, values[3])
        

# 🔹 ฟังก์ชันแก้ไขข้อมูล
def edit_product():
    selected = tree.focus()
    if not selected:
        messagebox.showwarning("เลือกข้อมูล", "กรุณาใส่ข้อมูลให้ถูกต้อง")
        return

    row_values = tree.item(selected, "values")
    for idx, row in enumerate(ws.iter_rows(min_row=2, values_only=False), start=2):
        if str(row[0].value) == row_values[0]:
            ws[f"B{idx}"].value = entry_product.get().strip() or row[1].value
            ws[f"C{idx}"].value = entry_name.get().strip() or row[2].value
            ws[f"D{idx}"].value = entry_price.get().strip() or row[3].value
            ws[f"E{idx}"].value = entry_amount.get().strip() or row[4].value
            wb.save(filename)
            messagebox.showinfo("สำเร็จ", "แก้ไขข้อมูลเรียบร้อยแล้ว ✅")
            load_data()
            clear_entries()
            return

# 🔹 ฟังก์ชันลบข้อมูล
def delete_product():
    selected = tree.focus()
    if not selected:
        messagebox.showwarning("เลือกข้อมูล", "กรุณาเลือกสินค้าที่ต้องการลบจากตาราง")
        return

    confirm = messagebox.askyesno("ยืนยัน", "ต้องการลบสินค้านี้หรือไม่?")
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
def search_product():
    search_id = entry_product.get().strip()
    if not search_id:
        messagebox.showwarning("กรอกข้อมูล", "กรุณากรอกสินค้าที่ต้องการค้นหา")
        return
    load_data(search_id)

# Export PDF All---------------------
def export_pdf():
    pdf_file = "product_report.pdf"
    c = canvas.Canvas(pdf_file,pagesize=A4)
    width,height = A4
    y=height-50

    c.setFont("THSarabunNew",28)
    c.drawString(50,y,"รายงานข้อมูลสินค้า")
    y-=40

    c.setFont("THSarabunNew",20)
    c.drawString(50,y,"ID")
    c.drawString(150,y,"name")
    c.drawString(300,y,"price")
    c.drawString(450,y,"amount")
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
    pdf_file = "product_report.pdf"
    c = canvas.Canvas(pdf_file,pagesize=A4)
    width,height = A4
    y=height-50

    c.setFont("THSarabunNew",28)
    c.drawString(50,y,"รายงานข้อมูลสินค้า")
    y-=50

    c.setFont("THSarabunNew",18)
    c.drawString(50,y,"รหัส")
    c.drawString(150,y,"ชื่อ")
    c.drawString(250,y,"ราคา")
    c.drawString(360,y,"จำนวน")
    y-=25
    c.line(50,y,500,y)
    y-=25

    for r in ws.iter_rows(min_row=2,values_only=True):
        c.drawString(50,y,str(r[0]))
        c.drawString(150,y,str(r[1]))
        c.drawString(250,y,str(r[2]))
        c.drawString(360,y,str(r[3]))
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
        messagebox.showwarning("เลือกข้อมูล","เลือกสินค้า")
        return

    v = tree.item(selected,"values")
    pdf_file = f"student_{v[0]}.pdf"
    c = canvas.Canvas(pdf_file,pagesize=A4)
    width,height = A4

    y = height-80
    c.setFont("THSarabunNew",28)
    c.drawString(50,y,"ข้อมูลสินค้า")
    y-=40

    c.setFont("THSarabunNew",20)
    c.drawString(50,y,f"รหัสสินค้า : {v[0]}"); y-=30
    c.drawString(50,y,f"ชื่อ : {v[1]}"); y-=30
    c.drawString(50,y,f"ราคา : {v[2]}"); y-=30
    c.drawString(50,y,f"จำนวนสินค้า : {v[3]}"); y-=30

    c.save()
    messagebox.showinfo("สำเร็จ","Export สินค้า 1 ชิ้น เรียบร้อย ✅")

    # เปิด PDF เลย
    os.startfile(pdf_file)   # <<==== สำคัญ

#END PDF------------------------

# 🔹 สร้างหน้าต่าง GUI
root = Tk()
root.title("โปรแกรมจัดการสินค้า")
root.geometry("700x450")

# ช่องกรอกข้อมูล
Label(root, text="รหัสสินค้า:").place(x=20, y=10)
entry_product = Entry(root)
entry_product.place(x=150, y=10, width=200)

Label(root, text="ชื่อสินค้า:").place(x=20, y=40)
entry_name = Entry(root)
entry_name.place(x=150, y=40, width=200)

Label(root, text="ราคาสินค้า:").place(x=20, y=70)
entry_price = Entry(root)
entry_price.place(x=150, y=70, width=200)

Label(root, text="จำนวนสินค้า:").place(x=20, y=100)
entry_amount = Entry(root)
entry_amount.place(x=150, y=100, width=200)

# ปุ่มควบคุม
Button(root, text="เพิ่มข้อมูล", command=add_product, bg="lightgreen").place(x=400, y=10, width=100)
Button(root, text="แก้ไขข้อมูล", command=edit_product, bg="lightgreen").place(x=400, y=50, width=100)
Button(root, text="ลบข้อมูล", command=delete_product, bg="lightgreen").place(x=400, y=90, width=100)
Button(root, text="ค้นหา", command=search_product, bg="lightgreen").place(x=520, y=10, width=100)
Button(root, text="แสดงทั้งหมด", command=lambda: load_data(), bg="lightgreen").place(x=520, y=50, width=100)
Button(root, text="ยกเลิก", command=clear_entries, bg="lightgreen").place(x=520, y=90, width=100)

Button(root,text="Export PDF ทั้งหมด",command=export_pdf,bg="lightblue").place(x=660,y=10,width=140)
Button(root,text="Export เฉพาะคน",command=export_selected_pdf,bg="lightblue").place(x=660,y=50,width=140)
#--------
# ตารางแสดงข้อมูล
columns = ("ID", "Name", "price", "amount")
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
