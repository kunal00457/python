import tkinter as tk
from tkinter import messagebox

# Menu Dictinary
menu = {
    "Pasta": 80,
    "Burger": 50,
    "Pizza":250,
    "Soft Drinks":75,
    "Cold Coffee":90,
    "Ice cfeam":65
}

# Function to update total amount
def update_total():
    total = sum(menu[item] for item in selected_items if selected_items[item].get())
    total_label.config(text = f"Total: {total} Rs") 

# Function to place order
def place_order():
    ordered_items = [item for item in selected_items if selected_items[item].get()]
    if ordered_items:
        order_summary = "\n".join(ordered_items)
        total_amount = sum(menu[item] for item in ordered_items)
        messagebox.showinfo("Order Placed", f"You Ordered:\n{order_summary}\nTotal:{total_amount} Rs")
    else:
        messagebox.showwarning("No Selection", "Please Select at least one item")

# Create a main window
root = tk.Tk()
root.title("Python Restaurant")
root.geometry("300x350")

# Heading lable
label = tk.Label(root, text = "Wlecome to Python Restaurant", font = ("Arial", 14 , "bold"))
label.pack(pady = 10)

# Dictionary to stores checkbox variable
selected_items = {}

# Creating checkbox for menu items
for item, price in menu.items():
    var = tk.BooleanVar()
    selected_items[item] = var
    chk = tk.Checkbutton(root, text = f"{item} = {price} Rs", variable = var, command = update_total)
    chk.pack(anchor = "w")

# Total label
total_label = tk.Label(root, text = "Total: 0 Rs", font = ("Arial", 12 , "bold"))
total_label.pack(pady = 10)

# Order button
order_button = tk.Button(root, text = "Place order", font = ("Arial", 14 ), bg = 'green', fg = 'whi te', command = place_order)
order_button.pack(pady = 10)

# Run Tkinter event loop
root.mainloop()
