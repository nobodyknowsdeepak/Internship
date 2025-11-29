import socket
import tkinter as tk
from tkinter import filedialog, messagebox

root = tk.Tk()
root.title("File Sender")
root.geometry("300x200")

def send_file():
    host = input_host.get().strip()
    port = 5001
    file_path = filedialog.askopenfilename(title="Select a File")
    if not file_path or not host:
        messagebox.showerror("Error", "Enter receiver IP and select a file.")
        return

    s = socket.socket()
    s.connect((host, port))
    with open(file_path, 'rb') as f:
        data = f.read(1024)
        while data:
            s.send(data)
            data = f.read(1024)
    s.close()
    messagebox.showinfo("Done", f"File '{file_path.split('/')[-1]}' sent successfully!")

tk.Label(root, text="Receiver IP:", font=('Arial', 12)).pack(pady=10)
input_host = tk.Entry(root)
input_host.pack(pady=5)
tk.Button(root, text="Send File", command=send_file, bg="blue", fg="white").pack(pady=30)
root.mainloop()
