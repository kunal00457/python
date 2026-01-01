import tkinter as tk
from tkinter import ttk

def show_selection():
    selected_value = combobox.get
    print(f"Selected: {selected_value}")

# Create the main window
root = tk.Tk()
root.title("Combobox Example")

# Create a combobox
combobox =ttk.Combobox(root)
combobox['values'] = ('Option 1','Option 2','Option 3','Option 4')
combobox.set("Select an Option")  # Default value
combobox.pack(pady=15)

# Button to show the select value
button = tk.Button(root, text="Show selection", command=show_selection)
button.pack(pady=15)

# Run the Application
root.mainloop()