import tkinter as tk

# Initialize window
root = tk.Tk()
root.title("Simple Calculator")

# Entry widget for input/output
entry = tk.Entry(root, width=20, borderwidth=5, font=('Arial', 16))
entry.grid(row=0, column=0, columnspan=4)

# Define button functions
def click(num):
    entry.insert(tk.END, str(num))

def clear():
    entry.delete(0, tk.END)

def evaluate():
    try:
        result = eval(entry.get())
        entry.delete(0, tk.END)
        entry.insert(0, result)
    except Exception:
        entry.delete(0, tk.END)
        entry.insert(0, "Error")

# Buttons layout
buttons = [
    ('7', 1, 0), ('8', 1, 1), ('9', 1, 2), ('/', 1, 3),
    ('4', 2, 0), ('5', 2, 1), ('6', 2, 2), ('*', 2, 3),
    ('1', 3, 0), ('2', 3, 1), ('3', 3, 2), ('-', 3, 3),
    ('0', 4, 0), ('.', 4, 1), ('+', 4, 2), ('=', 4, 3),
]

for (text, row, col) in buttons:
    cmd = evaluate if text == '=' else lambda x=text: click(x)
    tk.Button(root, text=text, width=5, height=2, font=('Arial', 14),
              command=cmd if text == '=' else cmd).grid(row=row, column=col)

tk.Button(root, text='C', width=5, height=2, font=('Arial', 14),
          command=clear).grid(row=5, column=0, columnspan=4, sticky="we")

root.mainloop()
