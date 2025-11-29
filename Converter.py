import tkinter as tk
from tkinter import ttk, messagebox

root = tk.Tk()
root.title("Unit Converter")
root.geometry("300x250")

# --- Conversion logic ---
def convert():
    try:
        value = float(entry.get())
        unit_from = from_unit.get()
        unit_to = to_unit.get()
        
        if category.get() == "Length":
            factors = {'Meter': 1, 'Kilometer': 1000, 'Centimeter': 0.01, 'Mile': 1609.34, 'Foot': 0.3048}
            result = value * factors[unit_from] / factors[unit_to]

        elif category.get() == "Weight":
            factors = {'Kilogram': 1, 'Gram': 0.001, 'Pound': 0.453592, 'Ounce': 0.0283495}
            result = value * factors[unit_from] / factors[unit_to]

        elif category.get() == "Temperature":
            result = temperature_convert(value, unit_from, unit_to)

        output_var.set(f"{result:.4g} {unit_to}")
    except ValueError:
        messagebox.showerror("Error", "Please enter a valid number.")


def temperature_convert(val, u_from, u_to):
    if u_from == u_to:
        return val
    if u_from == "Celsius":
        if u_to == "Fahrenheit": return (val * 9/5) + 32
        elif u_to == "Kelvin": return val + 273.15
    if u_from == "Fahrenheit":
        if u_to == "Celsius": return (val - 32) * 5/9
        elif u_to == "Kelvin": return (val + 459.67) * 5/9
    if u_from == "Kelvin":
        if u_to == "Celsius": return val - 273.15
        elif u_to == "Fahrenheit": return (val * 9/5) - 459.67


# --- UI Setup ---
category = tk.StringVar(value="Length")
tk.Label(root, text="Select Category:").pack(pady=5)
ttk.Combobox(root, textvariable=category, values=["Length", "Weight", "Temperature"], state="readonly").pack()

from_unit = tk.StringVar()
to_unit = tk.StringVar()
output_var = tk.StringVar()

def update_units(*_):
    c = category.get()
    if c == "Length":
        units = ['Meter', 'Kilometer', 'Centimeter', 'Mile', 'Foot']
    elif c == "Weight":
        units = ['Kilogram', 'Gram', 'Pound', 'Ounce']
    else:
        units = ['Celsius', 'Fahrenheit', 'Kelvin']
    from_unit.set(units[0])
    to_unit.set(units[1])
    from_menu['values'] = units
    to_menu['values'] = units

category.trace('w', update_units)

tk.Label(root, text="From:").pack(pady=(10,0))
from_menu = ttk.Combobox(root, textvariable=from_unit, state="readonly")
from_menu.pack()

tk.Label(root, text="To:").pack(pady=(10,0))
to_menu = ttk.Combobox(root, textvariable=to_unit, state="readonly")
to_menu.pack()

tk.Entry(root, textvariable=tk.StringVar(), text="Enter value:").pack_forget()
tk.Label(root, text="Enter value:").pack(pady=5)
entry = tk.Entry(root)
entry.pack()

tk.Button(root, text="Convert", command=convert).pack(pady=10)
tk.Label(root, textvariable=output_var, font=('Arial', 14, 'bold')).pack(pady=5)

update_units()
root.mainloop()
