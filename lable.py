# Tkinter
import tkinter as tk

def submit():
    print(f"Name: {name_entry.get()}")

root = tk.Tk()
root.title("Label Example")

# Create a Label
name_label = tk.Label(root, text="Enter your name: ")
name_label.pack()

# Create a n entry widget
name_entry = tk.Entry(root)
name_entry.pack()

# Create a submit button
submit_button = tk.Button(root, text="Submit", command=submit)
submit_button.pack()

root.mainloop()