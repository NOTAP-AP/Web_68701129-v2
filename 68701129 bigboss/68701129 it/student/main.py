import tkinter as tk
from tkinter import ttk, messagebox, filedialog
from datetime import datetime
import pandas as pd
import db  # เรียกใช้ db.py

MAIN_FONT = ("TH Saraban New", 16)

root = tk.Tk()
root.title("Employee Management")
root.geometry("900x600")

# -------------------- Search Frame --------------------
frm_search = tk.LabelFrame(root, text="ค้นหาข้อมูล", font=MAIN_FONT)
frm_search.pack(fill=tk.X, padx=10, pady=5)

tk.Label(frm_search, text="Studen Id:", font=MAIN_FONT).grid(row=0, column=0, padx=5, pady=5)
entry_search_first = tk.Entry(frm_search, font=MAIN_FONT)
entry_search_first.grid(row=0, column=1, padx=5, pady=5)

tk.Label(frm_search, text="First Name:", font=MAIN_FONT).grid(row=0, column=0, padx=5, pady=5)
entry_search_first = tk.Entry(frm_search, font=MAIN_FONT)
entry_search_first.grid(row=0, column=1, padx=5, pady=5)

tk.Label(frm_search, text="Last Name:", font=MAIN_FONT).grid(row=0, column=2, padx=5, pady=5)
entry_search_last = tk.Entry(frm_search, font=MAIN_FONT)
entry_search_last.grid(row=0, column=3, padx=5, pady=5)

tk.Label(frm_search, text="Phone:", font=MAIN_FONT).grid(row=0, column=4, padx=5, pady=5)
entry_search_phone = tk.Entry(frm_search, font=MAIN_FONT)
entry_search_phone.grid(row=0, column=5, padx=5, pady=5)

tk.Label(frm_search, text="Departmen:", font=MAIN_FONT).grid(row=0, column=0, padx=5, pady=5)
entry_search_first = tk.Entry(frm_search, font=MAIN_FONT)
entry_search_first.grid(row=0, column=1, padx=5, pady=5)

def search_employees():
    rows = db.search_employees(
        stu_id=entry_search_first.get(),
        firstname=entry_search_first.get(),
        lastname=entry_search_last.get(),
        phone=entry_search_phone.get(),
        departmenname=entry_search_first.get()
    )
    load_employees_into_tree(rows)

btn_search = tk.Button(frm_search, text="Search", font=MAIN_FONT, command=search_employees, bg="#4CAF50", fg="white")
btn_search.grid(row=0, column=6, padx=10)

# -------------------- Treeview Frame --------------------
tree_frame = tk.Frame(root)
tree_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=5)

columns = ("StudentID", "FirstName", "LastName", "PhoneNumber, Departmen")
tree = ttk.Treeview(tree_frame, columns=columns, show="headings")
tree.pack(fill=tk.BOTH, expand=True)

for col in columns:
    tree.heading(col, text=col)
    tree.column(col, width=150)

# -------------------- Bottom Frame: Buttons --------------------
frm_bottom = tk.Frame(root)
frm_bottom.pack(fill=tk.X, padx=10, pady=10)

# -------------------- Helper Functions --------------------
def load_employees_into_tree(rows):
    for i in tree.get_children():
        tree.delete(i)
    for r in rows:
        tree.insert("", tk.END, values=r)

def load_all_employees():
    rows = db.fetch_all_employees()
    load_employees_into_tree(rows)

def get_selected_employee():
    selected = tree.selection()
    if not selected:
        return None
    return tree.item(selected[0])['values']

# -------------------- Add Employee --------------------
def open_add_popup():
    popup = tk.Toplevel(root)
    popup.title("เพิ่มข้อมูลพนักงาน")
    popup.geometry("400x300")

    tk.Label(popup, text="Studen ID:", font=MAIN_FONT).pack(pady=5)
    entry_first = tk.Entry(popup, font=MAIN_FONT)
    entry_first.pack(pady=5)

    tk.Label(popup, text="First Name:", font=MAIN_FONT).pack(pady=5)
    entry_first = tk.Entry(popup, font=MAIN_FONT)
    entry_first.pack(pady=5)

    tk.Label(popup, text="Last Name:", font=MAIN_FONT).pack(pady=5)
    entry_last = tk.Entry(popup, font=MAIN_FONT)
    entry_last.pack(pady=5)

    tk.Label(popup, text="Phone Number:", font=MAIN_FONT).pack(pady=5)
    entry_phone = tk.Entry(popup, font=MAIN_FONT)
    entry_phone.pack(pady=5)

    tk.Label(popup, text="Departmen:", font=MAIN_FONT).pack(pady=5)
    entry_first = tk.Entry(popup, font=MAIN_FONT)
    entry_first.pack(pady=5)

    def do_add():
        studentid = entry_studenid.ge
        first = entry_first.get()
        last = entry_last.get()
        phone = entry_phone.get()
        if not first or not last or not phone:
            messagebox.showwarning("Warning", "กรุณากรอกข้อมูลให้ครบทุกช่อง")
            return
        db.insert_employee(first, last, phone)
        messagebox.showinfo("Success", "เพิ่มข้อมูลสำเร็จ")
        popup.destroy()
        load_all_employees()

    tk.Button(popup, text="เพิ่มข้อมูล", font=MAIN_FONT, command=do_add, bg="#4CAF50", fg="white").pack(pady=10)

# -------------------- Update Employee --------------------
def open_update_popup():
    sel = get_selected_employee()
    if not sel:
        messagebox.showwarning("Warning", "กรุณาเลือกพนักงาน")
        return
    emp_id, first, last, phone = sel

    popup = tk.Toplevel(root)
    popup.title("แก้ไขข้อมูลพนักงาน")
    popup.geometry("400x300")

    tk.Label(popup, text="First Name:", font=MAIN_FONT).pack(pady=5)
    entry_first = tk.Entry(popup, font=MAIN_FONT)
    entry_first.pack(pady=5)
    entry_first.insert(0, first)

    tk.Label(popup, text="Last Name:", font=MAIN_FONT).pack(pady=5)
    entry_last = tk.Entry(popup, font=MAIN_FONT)
    entry_last.pack(pady=5)
    entry_last.insert(0, last)

    tk.Label(popup, text="Phone Number:", font=MAIN_FONT).pack(pady=5)
    entry_phone = tk.Entry(popup, font=MAIN_FONT)
    entry_phone.pack(pady=5)
    entry_phone.insert(0, phone)

    def do_update():
        db.update_employee(emp_id, entry_first.get(), entry_last.get(), entry_phone.get())
        messagebox.showinfo("Success", "อัปเดตข้อมูลสำเร็จ")
        popup.destroy()
        load_all_employees()

    tk.Button(popup, text="บันทึกการแก้ไข", font=MAIN_FONT, command=do_update, bg="#2196F3", fg="white").pack(pady=10)

# -------------------- Delete Employee --------------------
def do_delete():
    sel = get_selected_employee()
    if not sel:
        messagebox.showwarning("Warning", "กรุณาเลือกพนักงาน")
        return
    emp_id = sel[0]
    if messagebox.askyesno("Confirm", "ต้องการลบพนักงานนี้หรือไม่?"):
        db.delete_employee(emp_id)
        messagebox.showinfo("Deleted", "ลบข้อมูลสำเร็จ")
        load_all_employees()

# -------------------- Export Excel --------------------
def export_to_excel():
    rows = db.fetch_all_employees()
    if not rows:
        messagebox.showinfo("Info", "ไม่มีข้อมูลให้ส่งออก")
        return
    df = pd.DataFrame(rows, columns=["EmployeeID", "FirstName", "LastName", "PhoneNumber"])
    now = datetime.now().strftime('%Y-%m-%d_%H%M%S')
    filename = f"employees_{now}.xlsx"
    path = filedialog.asksaveasfilename(defaultextension='.xlsx', initialfile=filename,
                                        filetypes=[("Excel files", "*.xlsx")])
    if path:
        df.to_excel(path, index=False)
        messagebox.showinfo("Exported", f"ส่งออกไฟล์สำเร็จ: {path}")

# -------------------- Buttons --------------------
btn_add = tk.Button(frm_bottom, text="เพิ่มข้อมูล", command=open_add_popup, width=15, font=MAIN_FONT, bg="#4CAF50", fg="white")
btn_add.pack(side=tk.LEFT, padx=5)

btn_update = tk.Button(frm_bottom, text="แก้ไขข้อมูล", command=open_update_popup, width=15, font=MAIN_FONT)
btn_update.pack(side=tk.LEFT, padx=5)

btn_delete = tk.Button(frm_bottom, text="ลบข้อมูล", command=do_delete, width=15, font=MAIN_FONT, bg="#F44336", fg="white")
btn_delete.pack(side=tk.LEFT, padx=5)

btn_export = tk.Button(frm_bottom, text="Export → Excel", command=export_to_excel, width=18, font=MAIN_FONT)
btn_export.pack(side=tk.RIGHT, padx=5)

# -------------------- Load initial data --------------------
load_all_employees()

root.mainloop()
