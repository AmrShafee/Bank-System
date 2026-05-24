import tkinter as tk
from tkinter import messagebox

balance = 0

def show_balance():
    messagebox.showinfo("Balance", f"Your balance is: {balance:.2f} LE")

def deposit():
    global balance
    try:
        amount = float(entry.get())
        if amount <= 0:
            messagebox.showerror("Error", "Amount must be greater than 0")
        else:
            balance += amount
            entry.delete(0, tk.END)
            messagebox.showinfo("Success", "Deposit successful")
    except:
        messagebox.showerror("Error", "Please enter a valid number")

def withdraw():
    global balance
    try:
        amount = float(entry.get())
        if amount > balance:
            messagebox.showerror("Error", "Insufficient funds")
        elif amount <= 0:
            messagebox.showerror("Error", "Amount must be greater than 0")
        else:
            balance -= amount
            entry.delete(0, tk.END)
            messagebox.showinfo("Success", "Withdrawal successful")
    except:
        messagebox.showerror("Error", "Please enter a valid number")

root = tk.Tk()
root.title("Arab Bank")
root.geometry("300x250")
root.resizable(False, False)

title_label = tk.Label(root, text="Arab Bank System", font=("Arial", 14, "bold"))
title_label.pack(pady=10)

label = tk.Label(root, text="Enter Amount:")
label.pack()

entry = tk.Entry(root, width=25)
entry.pack(pady=5)

btn_balance = tk.Button(root, text="Show Balance", width=20, command=show_balance)
btn_balance.pack(pady=5)

btn_deposit = tk.Button(root, text="Deposit", width=20, command=deposit)
btn_deposit.pack(pady=5)

btn_withdraw = tk.Button(root, text="Withdraw", width=20, command=withdraw)
btn_withdraw.pack(pady=5)

root.mainloop() 
