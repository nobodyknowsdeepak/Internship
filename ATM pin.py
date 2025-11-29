import tkinter as tk
from tkinter import messagebox

# --- Setup ---
root = tk.Tk()
root.title("ATM System")

PIN = "1234"    # pre-set PIN
balance = 2500  # demo balance

# --- Functions ---
def check_pin():
    entered_pin = pin_entry.get()
    if entered_pin == PIN:
        show_main_menu()
    else:
        messagebox.showerror("Error", "Incorrect PIN")
        pin_entry.delete(0, tk.END)

def show_main_menu():
    # Destroy login widgets
    for widget in root.winfo_children():
        widget.destroy()

    tk.Label(root, text="Welcome!", font=('Arial', 16)).pack(pady=20)

    tk.Button(root, text="Check Balance", width=20, command=show_balance).pack(pady=5)
    tk.Button(root, text="Withdraw Money", width=20, command=withdraw_money).pack(pady=5)
    tk.Button(root, text="Exit", width=20, command=root.quit).pack(pady=20)

def show_balance():
    messagebox.showinfo("Balance", f"Your balance is ₹{balance}")

def withdraw_money():
    withdraw_window = tk.Toplevel(root)
    withdraw_window.title("Withdraw")
    tk.Label(withdraw_window, text="Enter amount:").pack(pady=10)

    amount_entry = tk.Entry(withdraw_window)
    amount_entry.pack(pady=5)

    def process_withdraw():
        global balance
        try:
            amt = float(amount_entry.get())
            if amt <= 0:
                raise ValueError
            if amt > balance:
                messagebox.showwarning("Error", "Insufficient funds")
            else:
                balance -= amt
                messagebox.showinfo("Success", f"Withdrawn ₹{amt}. New balance: ₹{balance}")
                withdraw_window.destroy()
        except ValueError:
            messagebox.showerror("Invalid", "Enter a valid amount")

    tk.Button(withdraw_window, text="Withdraw", command=process_withdraw).pack(pady=10)

# --- PIN Screen ---
tk.Label(root, text="Enter PIN:", font=('Arial', 14)).pack(pady=20)

pin_entry = tk.Entry(root, show="*", font=('Arial', 14))
pin_entry.pack(pady=5)

tk.Button(root, text="Enter", command=check_pin, width=10).pack(pady=10)

root.mainloop()
