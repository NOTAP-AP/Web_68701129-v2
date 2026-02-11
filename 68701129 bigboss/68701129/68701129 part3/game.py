import tkinter as tk
import random
import time

# ตัวแปรที่ใช้เก็บคะแนนและเวลา
score = 0
time_left = 30  # เวลานับถอยหลัง 30 วินาที
game_running = False

# ฟังก์ชันสำหรับเริ่มเกมใหม่
def start_game():
    global score, time_left, game_running
    score = 0
    time_left = 30
    game_running = True
    canvas.delete("all")
    canvas.create_text(400, 30, text=f"คะแนน: {score}", font=('Helvetica', 20), fill='black', tag="score")
    canvas.create_text(400, 60, text=f"เวลา: {time_left}s", font=('Helvetica', 20), fill='black', tag="time")
    create_target()
    update_timer()

# ฟังก์ชันสำหรับสร้างเป้าหมายใหม่
def create_target():
    global target
    if not game_running: return  # ถ้าเกมไม่ได้เล่น ไม่ให้ทำอะไร

    # สุ่มตำแหน่งของเป้าหมาย
    x = random.randint(50, 750)
    y = random.randint(50, 750)
    
    # สร้างเป้าหมายเป็นวงกลมสีแดง (เพิ่มขนาดให้ใหญ่ขึ้น)
    target = canvas.create_oval(x-30, y-30, x+30, y+30, fill="red", tag="target")
    move_target(target)

# ฟังก์ชันสำหรับเคลื่อนที่เป้าหมาย
def move_target(target):
    if not game_running: return  # ถ้าเกมไม่ได้เล่น ไม่ให้ทำอะไร

    # เคลื่อนที่เป้าหมายในทิศทางสุ่ม
    canvas.move(target, random.randint(-15, 15), random.randint(-15, 15))

    # เช็คตำแหน่งของเป้าหมาย หากมันอยู่ใกล้ขอบจอ ก็ให้กลับทิศทาง
    target_coords = canvas.coords(target)
    if target_coords[0] <= 0 or target_coords[2] >= 800:
        canvas.move(target, random.randint(10, 20), random.randint(10, 20))
    if target_coords[1] <= 0 or target_coords[3] >= 800:
        canvas.move(target, random.randint(10, 20), random.randint(10, 20))
    
    # เคลื่อนที่ซ้ำทุก 100ms
    canvas.after(100, move_target, target)

# ฟังก์ชันเช็คการชนเมื่อคลิก
def check_hit(event):
    global score
    if not game_running: return  # ถ้าเกมไม่ได้เล่น ไม่ให้ทำอะไร

    mouse_x = event.x
    mouse_y = event.y
    target_coords = canvas.coords(target)

    # ตรวจสอบว่าเมาส์คลิกอยู่ในพื้นที่ของเป้าหมายหรือไม่
    if target_coords[0] <= mouse_x <= target_coords[2] and target_coords[1] <= mouse_y <= target_coords[3]:
        score += 1
        canvas.itemconfig("score", text=f"คะแนน: {score}")
        canvas.delete(target)  # ลบเป้าหมายเก่า
        create_target()  # สร้างเป้าหมายใหม่

# ฟังก์ชันนับถอยหลังเวลา
def update_timer():
    global time_left, game_running
    if not game_running: return  # ถ้าเกมไม่ได้เล่น ไม่ให้ทำอะไร

    if time_left > 0:
        time_left -= 1
        canvas.itemconfig("time", text=f"เวลา: {time_left}s")
        canvas.after(1000, update_timer)  # อัพเดตเวลาใหม่ทุก ๆ 1 วินาที
    else:
        game_over()

# ฟังก์ชันเมื่อเกมจบ
def game_over():
    global game_running
    game_running = False
    canvas.create_text(400, 400, text="เกมจบ!", font=('Helvetica', 30, 'bold'), fill='red')
    canvas.create_text(400, 450, text=f"คะแนนรวม: {score}", font=('Helvetica', 20), fill='black')

# ฟังก์ชันสำหรับออกจากเกม
def exit_game():
    root.quit()

# สร้างหน้าต่างหลัก
root = tk.Tk()
root.title("Aim Lab")

# สร้าง Canvas สำหรับการวาด (ขยายขนาดจอเป็น 800x800)
canvas = tk.Canvas(root, width=800, height=800)
canvas.pack()

# สร้างปุ่มเริ่มเกม
start_button = tk.Button(root, text="เริ่มเกม", command=start_game)
start_button.pack(pady=10)

# สร้างปุ่มออกจากเกม
exit_button = tk.Button(root, text="ออกจากเกม", command=exit_game)
exit_button.pack(pady=10)

# เชื่อมต่อการคลิกเมาส์เพื่อยิง
canvas.bind("<Button-1>", check_hit)

# เริ่มต้นการแสดงผล
root.mainloop()
