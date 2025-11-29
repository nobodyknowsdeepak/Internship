import tkinter as tk
from tkinter import ttk, messagebox

root = tk.Tk()
root.title("Movie Ticket Booking")
root.geometry("400x400")

# --- Data ---
movies = {
    "Inception": 200,
    "Oppenheimer": 250,
    "Interstellar": 220,
    "The Dark Knight": 180
}

selected_movie = tk.StringVar(value=list(movies.keys())[0])
tickets_var = tk.IntVar(value=1)
total_var = tk.StringVar(value="Total: ₹0")
username = tk.StringVar()

# --- Functions ---
def update_total(*_):
    price = movies[selected_movie.get()]
    count = tickets_var.get()
    total_var.set(f"Total: ₹{price * count}")

def book_tickets():
    name = username.get().strip()
    if not name:
        messagebox.showwarning("Missing Info", "Enter your name.")
        return
    total = movies[selected_movie.get()] * tickets_var.get()
    messagebox.showinfo(
        "Booking Confirmed",
        f"🎬 Movie: {selected_movie.get()}\n"
        f"🎟 Tickets: {tickets_var.get()}\n"
        f"💰 Total Paid: ₹{total}\{total}\n\nEnjoy your show, {name}{name}!"
    )
    username.set("")
    tickets_var.set(1)
    selected_movie.set(list(movies.keys())[0])
    update_total()

# --- UI Layout ---
tk.Label(root, text="Movie Ticket Booking", font=('Arial', 16, 'bold')).pack(pady=10)

tk.Label(root, text="Enter your name:").pack()
tk.Entry(root, textvariable=username).pack(pady=5)

tk.Label(root, text="Select Movie:").pack()
ttk.Combobox(root, textvariable=selected_movie, values=list(movies.keys()), state="readonly").pack(pady=5)

tk.Label(root, text="Number of Tickets:").pack()
tk.Spinbox(root, from_=1, to=10, textvariable=tickets_var, command=update_total).pack(pady=5)

tk.Label(root, textvariable=total_var, font=('Arial', 14, 'bold')).pack(pady=10)
tk.Button(root, text="Book Now", command=book_tickets, width=15, bg="green", fg="white").pack(pady=10)

update_total()
root.mainloop()
