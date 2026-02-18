from openpyxl import Workbook
import os

# ชื่อไฟล์ Excel ที่จะบันทึก
filename = "student_data.xlsx"

# ถ้ายังไม่มีไฟล์ ให้สร้างใหม่
if not os.path.exists(filename):
    wb = Workbook()
    ws = wb.active
    ws.title = "Students"

    # เขียนหัวตาราง
    ws.append(["รหัสนักศึกษา", "ชื่อนักศึกษา", "สาขา", "ชั้นปี","เบอร์โทรศัพท์"])
    wb.save(filename)
    print("สร้างไฟล์ใหม่เรียบร้อยแล้ว ✅")

# เปิดไฟล์เพื่อเพิ่มข้อมูล
from openpyxl import load_workbook

wb = load_workbook(filename)
ws = wb.active

# วนลูปเพิ่มข้อมูลนักศึกษา
while True:
    student_id = input("กรอกรหัสนักศึกษา (หรือพิมพ์ 'exit' เพื่อออก): ")
    if student_id.lower() == "exit":
        break
    name = input("กรอกชื่อนักศึกษา: ")
    major = input("กรอกสาขา: ")
    year = input("กรอกชั้นปี: ")
    phone = input("กรอกเบอร์โทรศัพท์: ")

    # เพิ่มข้อมูลลงในแถวถัดไป
    ws.append([student_id, name, major, year , phone])
    print("✅ บันทึกข้อมูลเรียบร้อยแล้ว\n")

# บันทึกไฟล์ Excel
wb.save(filename)
print(f"ข้อมูลทั้งหมดถูกบันทึกในไฟล์ {filename}")

