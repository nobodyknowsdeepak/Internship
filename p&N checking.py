import tkinter as tk
from tkinter import messagebox

root = tk.Tk()
root.title("Positive/Negative Checker")
root.geometry("300x200")

num_var = tk.StringVar()

def check_number():
    try:
        num = float(num_var.get())
        if num > 0:
            messagebox.showinfo("Result", f"{num}{num} is Positive ✅")
        elif num < 0:
            messagebox.showinfo("Result", f"{num}{num} is Negative ❌")
        else:
            messagebox.showinfo("Result", f"The number is Zero ⚪")
    except ValueError:
        messagebox.showerror("Error", "Enter a valid numeric value.")

tk.Label(root, text="Enter a number:", font=('Arial', 12)).pack(pady=10)
tk.Entry(root, textvariable=num_var, font=('Arial', 12)).pack(pady=5)

tk.Button(root, text="Check", command=check_number, bg="blue", fg="white").pack(pady=10)

root.mainloop()
