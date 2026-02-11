#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
POS v4 - Modern UI (ttkbootstrap 'cosmo') - Layout L2-B (Stock Top / Cart Middle / Payment Bottom PB2)
Behavior: merge same ProductID into one cart line (CartMode C1)
Button Style: B - ใช้ไอคอนจาก ttkbootstrap หากไม่พบจะ fallback เป็น emoji
SizeMode: S-StockHeavy (Stock 65% / Cart 35%)
SlipFont: Courier New, size 10 (monospace) for preview
Comments: developer-oriented explanations in Thai (style B)
File: pos_cosmo_l2_fixed.py
"""

# ---------------- imports ----------------
try:
    import ttkbootstrap as tb  # modern themed ttk
    from ttkbootstrap.constants import *
    from ttkbootstrap import Style
    TB_AVAILABLE = True
    # try load Icon helper if available
    try:
        from ttkbootstrap.icons import Icon
        ICON_AVAILABLE = True
    except Exception:
        Icon = None
        ICON_AVAILABLE = False
except Exception:
    # fallback to standard tkinter.ttk
    import tkinter as tk
    from tkinter import ttk
    TB_AVAILABLE = False
    ICON_AVAILABLE = False

import tkinter as tk
from tkinter import ttk, messagebox
import pandas as pd
from datetime import datetime
import os

# ----------------- Configuration -----------------
PRODUCTS_FILE = "products.xlsx"   # สินค้า master
SALES_FILE = "sales.xlsx"         # บันทึกรายการขาย (transaction log)
SLIP_FILE = "slip.txt"            # เก็บ slip เป็น text append
VAT_RATE = 0.07                   # ภาษี 7%
SLIP_WIDTH = 48                   # thermal 80mm -> 48 chars
THEME = "cosmo"                   # ttkbootstrap theme (if available)

# ------------------ Init sample data ------------------
if not os.path.exists(PRODUCTS_FILE):
    sample = pd.DataFrame([
        {"ProductID": "P001", "ProductName": "Coke 320ml", "Price": 18.0, "QtyStock": 20},
        {"ProductID": "P002", "ProductName": "Pepsi 320ml", "Price": 18.0, "QtyStock": 15},
        {"ProductID": "P003", "ProductName": "Water 600ml", "Price": 10.0, "QtyStock": 30},
        {"ProductID": "P004", "ProductName": "Sandwich", "Price": 45.0, "QtyStock": 8},
    ])
    sample.to_excel(PRODUCTS_FILE, index=False)

df_products = pd.read_excel(PRODUCTS_FILE)

# ------------------ App UI Bootstrapping ------------------
if TB_AVAILABLE:
    style = Style(theme=THEME)
    root = style.master
    root.title("POS - DD Shop (L2-B Layout)")
else:
    root = tk.Tk()
    root.title("POS v4 - Basic Theme - L2-B Layout")

# Global cart model (list of dicts)
cart = []

# ------------------ Helpers ------------------
def format_currency(x):
    try:
        return f"{x:,.2f}"
    except Exception:
        return "0.00"

def refresh_stock_table():
    """อัพเดทตารางสินค้าจาก df_products"""
    for i in tree_products.get_children():
        tree_products.delete(i)
    for idx, row in df_products.iterrows():
        tree_products.insert("", "end", values=[row["ProductID"], row["ProductName"], format_currency(row["Price"]), int(row["QtyStock"])])

def refresh_cart():
    """Rebuild cart view จาก model และ update totals"""
    for i in tree_cart.get_children():
        tree_cart.delete(i)
    for item in cart:
        lt = item["Qty"] * item["Price"]
        tree_cart.insert("", "end", values=[item["ProductID"], item["ProductName"], item["Qty"], format_currency(item["Price"]), format_currency(lt)])
    calculate_totals()

def find_product(pid):
    """Return product row (Series) if found, else None"""
    row = df_products[df_products.ProductID == pid]
    if row.empty:
        return None
    return row.iloc[0]

def add_cart_from_input(pid_input, qty_input):
    """
    เพิ่มสินค้าเข้าสู่ cart (merge behavior C1)
    - ถ้าพบสินค้าซ้ำ ให้เพิ่ม Qty ในรายการเดิม
    - ตรวจสอบ stock ก่อนเพิ่ม
    """
    pid = str(pid_input).strip()
    if pid == "":
        messagebox.showwarning("Input", "กรุณากรอก ProductID หรือดับเบิลคลิกเลือกสินค้าที่ตารางสินค้า")
        return
    try:
        qty = int(qty_input)
        if qty <= 0:
            raise ValueError("Qty ต้องเป็นบวก")
    except Exception as e:
        messagebox.showerror("Input Error", f"จำนวนไม่ถูกต้อง: {e}")
        return

    prod = find_product(pid)
    if prod is None:
        messagebox.showerror("Error", "ไม่พบรหัสสินค้า")
        return

    stock = int(prod["QtyStock"])
    existing = next((it for it in cart if it["ProductID"] == pid), None)
    in_cart_qty = existing["Qty"] if existing else 0
    if in_cart_qty + qty > stock:
        messagebox.showerror("Stock", "จำนวนในสต็อกไม่เพียงพอ")
        return

    if existing:
        existing["Qty"] += qty
    else:
        cart.append({"ProductID": pid, "ProductName": prod["ProductName"], "Qty": qty, "Price": float(prod["Price"])})
    refresh_cart()
    entry_pid.delete(0, "end"); entry_qty.delete(0, "end"); entry_pid.focus_set()

def on_product_double_click(event):
    """Double-click ที่ stock -> เพิ่ม qty=1 ลง cart"""
    sel = tree_products.selection()
    if not sel:
        return
    pid = tree_products.item(sel[0])["values"][0]
    add_cart_from_input(pid, 1)

def add_cart_button():
    add_cart_from_input(entry_pid.get(), entry_qty.get())

def cancel_selected_item():
    """ลบรายการที่ selected ใน cart"""
    sel = tree_cart.selection()
    if not sel:
        return
    try:
        index = tree_cart.index(sel[0])
        if 0 <= index < len(cart):
            del cart[index]
            refresh_cart()
    except Exception as e:
        messagebox.showerror("Error", f"ลบรายการไม่สำเร็จ: {e}")

def increase_qty_selected(delta=1):
    """เพิ่ม/ลด จำนวน ของ selected cart item (ตรวจสต็อก)"""
    sel = tree_cart.selection()
    if not sel:
        return
    idx = tree_cart.index(sel[0])
    if 0 <= idx < len(cart):
        new_qty = cart[idx]["Qty"] + delta
        if new_qty <= 0:
            del cart[idx]
        else:
            prod = find_product(cart[idx]["ProductID"])
            if prod is not None and new_qty > int(prod["QtyStock"]):
                messagebox.showerror("Stock", "จำนวนในสต็อกไม่เพียงพอ")
                return
            cart[idx]["Qty"] = new_qty
        refresh_cart()

def calculate_totals():
    """คำนวนยอดรวม, vat และแสดงใน summary label"""
    subtotal = sum([it["Qty"] * it["Price"] for it in cart])
    vat = round(subtotal * VAT_RATE, 2)
    total = round(subtotal + vat, 2)
    lbl_summary.config(text=f"Subtotal: {format_currency(subtotal)}   VAT7%: {format_currency(vat)}   Total: {format_currency(total)}")
    return subtotal, vat, total

def update_change(event=None):
    """คำนวนเงินทอนเมื่อกรอกเงินสด"""
    try:
        subtotal, vat, total = calculate_totals()
        cash = float(entry_cash.get())
        ch = cash - total
        if ch < 0: ch = 0
        lbl_change.config(text=f"เงินทอน: {format_currency(ch)}")
    except Exception:
        lbl_change.config(text="เงินทอน: 0.00")

# ------------------ Build slip text ------------------
def build_slip_text(sale_id=None, cash=None, change=None):
    """
    สร้างข้อความ slip เป็น string (monospace)
    """
    lines = []
    lines.append("DD Shop - Receipt")
    lines.append(f"Date: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    if sale_id:
        lines.append(f"SaleID: {sale_id}")
    lines.append("-"*SLIP_WIDTH)
    lines.append(f"{'สินค้า':15}{'Qty':5}{'ราคา':8}{'รวม':10}")
    lines.append("-"*SLIP_WIDTH)

    for item in cart:
        name = item['ProductName'][:15]
        qty = str(item['Qty'])
        price = format_currency(item['Price'])
        total = format_currency(item['Qty']*item['Price'])
        lines.append(f"{name:15}{qty:>5}{price:>8}{total:>10}")

    subtotal, vat, total_amt = calculate_totals()
    lines.append("-"*SLIP_WIDTH)
    lines.append(f"{'Subtotal:':>30}{format_currency(subtotal):>18}")
    lines.append(f"{'VAT7%:':>30}{format_currency(vat):>18}")
    lines.append(f"{'Total:':>30}{format_currency(total_amt):>18}")
    if cash is not None:
        lines.append(f"{'Cash:':>30}{format_currency(cash):>18}")
    if change is not None:
        lines.append(f"{'Change:':>30}{format_currency(change):>18}")
    lines.append("-"*SLIP_WIDTH)
    lines.append("Thank you for shopping!")
    return "\n".join(lines)

def show_receipt_popup(txt):
    """แสดงสลิปใน popup ใช้ monospace font Courier New ขนาด 10"""
    w = tk.Toplevel(root)
    w.title("Slip Preview")
    w.geometry("480x520")
    t = tk.Text(w, font=("Courier New", 10))
    t.pack(fill="both", expand=True)
    t.insert("1.0", txt)
    t.config(state="disabled")
    if TB_AVAILABLE:
        ttk_btn = tb.Button(w, text="Close", bootstyle="secondary", command=w.destroy)
        ttk_btn.pack(pady=6)
    else:
        ttk.Button(w, text="Close", command=w.destroy).pack(pady=6)

def print_slip_preview():
    txt = build_slip_text()
    show_receipt_popup(txt)

def finalize_payment():
    """บันทึกการขาย อัพเดทสต็อก แสดง slip และเคลียร์ cart"""
    global df_products, cart
    if len(cart) == 0:
        messagebox.showwarning("Warn", "Cart empty")
        return
    try:
        subtotal, vat, total = calculate_totals()
        try:
            cash = float(entry_cash.get())
        except Exception:
            messagebox.showerror("Error", "กรอกเงินสดให้ถูกต้อง")
            return
        if cash < total:
            messagebox.showerror("Error", "เงินไม่พอ")
            return
        change = round(cash - total, 2)
        sale_id = datetime.now().strftime("%Y%m%d%H%M%S")

        # อัพเดทสต็อก
        for it in cart:
            pid = it["ProductID"]
            df_products.loc[df_products.ProductID == pid, "QtyStock"] -= it["Qty"]
        df_products.to_excel(PRODUCTS_FILE, index=False)

        # บันทึกลง SALES_FILE
        if not os.path.exists(SALES_FILE):
            df_sales = pd.DataFrame(columns=["Date", "ProductID", "ProductName", "Qty", "Price"])
        else:
            df_sales = pd.read_excel(SALES_FILE)
        for it in cart:
            new_row = {
                "Date": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
                "ProductID": it["ProductID"],
                "ProductName": it["ProductName"],
                "Qty": it["Qty"],
                "Price": it["Price"]
            }
            df_sales = pd.concat([df_sales, pd.DataFrame([new_row])], ignore_index=True)
        df_sales.to_excel(SALES_FILE, index=False)

        # สร้างและแสดงสลิป
        txt = build_slip_text(sale_id=sale_id, cash=cash, change=change)
        with open(SLIP_FILE, "a", encoding="utf-8") as f:
            f.write(txt + "\n\n")
        show_receipt_popup(txt)

        # เคลียร์ cart และ refresh UI
        cart.clear()
        refresh_cart()
        entry_cash.delete(0, "end")
        lbl_change.config(text="เงินทอน: 0.00")
        lbl_summary.config(text="Subtotal: 0.00   VAT7%: 0.00   Total: 0.00")
        refresh_stock_table()

    except Exception as e:
        messagebox.showerror("Internal Error", f"เกิดข้อผิดพลาด: {e}")

# ------------------ UI Layout L2-B ------------------
root.rowconfigure(0, weight=65)
root.rowconfigure(1, weight=35)
root.rowconfigure(2, weight=0)
root.columnconfigure(0, weight=1)

# Top - Stock frame
frame_stock = ttk.Frame(root, padding=10)
frame_stock.grid(row=0, column=0, sticky="nsew", padx=10, pady=(10,6))
ttk.Label(frame_stock, text="สินค้าคงคลัง (ดับเบิลคลิกเพื่อเพิ่ม)", font=("Arial", 12, "bold")).pack(anchor="w", pady=(0,6))
tree_products = ttk.Treeview(frame_stock, columns=("pid","name","price","stock"), show="headings", height=12)
for c, w in zip(("pid","name","price","stock"), (10, 50, 12, 10)):
    tree_products.heading(c, text=c)
    tree_products.column(c, width=w, anchor="w")
tree_products.pack(fill="both", expand=True)
tree_products.bind("<Double-1>", on_product_double_click)

# Middle - Cart frame
frame_cart = ttk.Frame(root, padding=10, relief="flat")
frame_cart.grid(row=1, column=0, sticky="nsew", padx=10, pady=(6,6))
frame_cart.rowconfigure(0, weight=1); frame_cart.columnconfigure(0, weight=1)

ttk.Label(frame_cart, text="Cart", font=("Arial", 12, "bold")).grid(row=0, column=0, sticky="w", pady=(0,6))
tree_cart = ttk.Treeview(frame_cart, columns=("pid","name","qty","price","total"), show="headings", height=8)
for c, w in zip(("pid","name","qty","price","total"), (10, 60, 8, 12, 14)):
    tree_cart.heading(c, text=c)
    tree_cart.column(c, width=w, anchor="w")
tree_cart.grid(row=1, column=0, sticky="nsew")

# Cart controls
controls = ttk.Frame(frame_cart)
controls.grid(row=2, column=0, sticky="ew", pady=(8,0))
controls.columnconfigure(7, weight=1)

ttk.Label(controls, text="ProductID").grid(row=0, column=0, padx=4)
entry_pid = ttk.Entry(controls, width=14); entry_pid.grid(row=0, column=1, padx=4)
ttk.Label(controls, text="Qty").grid(row=0, column=2, padx=4)
entry_qty = ttk.Entry(controls, width=6); entry_qty.grid(row=0, column=3, padx=4)

def make_button(parent, text, command, icon_name=None, width=14, bootstyle="primary"):
    if TB_AVAILABLE and ICON_AVAILABLE and Icon is not None and icon_name is not None:
        try:
            ic = Icon(icon_name, size=(14,14))
            btn = tb.Button(parent, text=f' {text}', bootstyle=bootstyle, image=ic, compound='left', width=width, command=command)
            btn.image_ref = ic
            return btn
        except Exception:
            pass
    emoji_map = {"cart": "🛒", "trash": "🗑️", "money": "💵", "file": "🧾", "update": "🔄"}
    emoji = emoji_map.get(icon_name, "")
    btn = ttk.Button(parent, text=f"{emoji} {text}", command=command, width=width)
    return btn

btn_add = make_button(controls, "Add", add_cart_button, icon_name="cart", width=12)
btn_add.grid(row=0, column=4, padx=6)
btn_cancel = make_button(controls, "Cancel", cancel_selected_item, icon_name="trash", width=12)
btn_cancel.grid(row=0, column=5, padx=6)

# quick qty inc/dec
qty_ctrl = ttk.Frame(controls)
qty_ctrl.grid(row=0, column=6, sticky="e")
btn_inc = ttk.Button(qty_ctrl, text="+", width=3, command=lambda: increase_qty_selected(1)); btn_inc.grid(row=0, column=0, padx=2)
btn_dec = ttk.Button(qty_ctrl, text="-", width=3, command=lambda: increase_qty_selected(-1)); btn_dec.grid(row=0, column=1, padx=2)

# Bottom - Payment bar (PB2)
frame_pay = ttk.Frame(root, padding=8, relief="raised")
frame_pay.grid(row=2, column=0, sticky="ew", padx=10, pady=(6,10))
frame_pay.columnconfigure(0, weight=1)
frame_pay.columnconfigure(1, weight=0)

left_pay = ttk.Frame(frame_pay)
left_pay.grid(row=0, column=0, sticky="w")
lbl_summary = ttk.Label(left_pay, text="Subtotal: 0.00   VAT7%: 0.00   Total: 0.00", font=("Arial", 10))
lbl_summary.grid(row=0, column=0, sticky="w", pady=(0,4))
ttk.Label(left_pay, text="เงินสด:").grid(row=1, column=0, sticky="w")
entry_cash = ttk.Entry(left_pay, width=10); entry_cash.grid(row=1, column=1, sticky="w", padx=(4,0))
entry_cash.bind("<KeyRelease>", update_change)
lbl_change = ttk.Label(left_pay, text="เงินทอน: 0.00", font=("Arial",10,"bold"))
lbl_change.grid(row=2, column=0, columnspan=2, sticky="w")

right_pay = ttk.Frame(frame_pay)
right_pay.grid(row=0, column=1, sticky="e")
btn_slip = make_button(right_pay, "Slip Preview", print_slip_preview, icon_name="file", width=14); btn_slip.grid(row=0, column=0, padx=4)
btn_pay = make_button(right_pay, "Payment", finalize_payment, icon_name="money", width=14); btn_pay.grid(row=0, column=1, padx=4)

# ------------------ Init ------------------
refresh_stock_table()
refresh_cart()

root.geometry("700x700")
root.mainloop()
#สรุปทำ POS Desktop ด้วย Python + Tkinter + ttkbootstrap