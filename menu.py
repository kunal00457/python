import tkinter as tk
from tkinter import messagebox

def new_file():
    messagebox.showinfo("New File","New File Created!")

def open_file():
    messagebox.showinfo("Open File","File Opened!")

def save_file():
    messagebox.showinfo("Save File","File Saved!")

def exit_app():
    root.quit()

# Cretae the main window
root = tk.Tk()
root.title("Menu Exapmle")

# Create a menu bar
menu_bar =tk.Menu(root)

# Create a file menu
file_menu =tk.Menu(menu_bar, tearoff = 0)
file_menu.add_command(label = "New", command = new_file)
file_menu.add_command(label = "Open", command = open_file)
file_menu.add_command(label = "Save", command = save_file)
file_menu.add_separator()
file_menu.add_command(label = "Exit", command = exit_app)

# Add the file to menu bar
menu_bar.add_cascade(label = "File", menu = file_menu)

# Confihure the menu bar
root.config(menu = menu_bar)

# Start the main event loop
root.mainloop()