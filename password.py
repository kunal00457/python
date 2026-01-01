import tkinter as tk
from tkinter import messagebox

def validate_password():
    password = password_entry.get()
    if len(password) < 8:
        messagebox.showerror("Error", "Password must be at least 8 character long.")
        return
    if not any(char.isdigit() for char in password):
        messagebox.showerror("Error","Password must contain at least one digit.")
        return
    if not any(char.isalpha() for char in password):
        messagebox.showerror("Error","Password must at least contain one letter.")
        return
    messagebox.showinfo("Success","Password is valid!")

# Setting up the main window
root = tk.Tk()
root.title("Password validation")

# Create  albel and entry for the password
password_label = tk.Label(root, text="Enter Password:")
password_label.pack(pady=15)

password_entry  = tk.Entry(root, show="*")
password_entry.pack(pady=15)

# Creating a button to validate the password
validate_button = tk.Button(root, text="Validate Password", command=validate_password)
validate_button.pack(pady=30)

# Running the Application
root.mainloop()