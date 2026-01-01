import tkinter as tk

def on_button_click():
    label.config(text="Button Clicked")

# Create the main windoe
root = tk.Tk()
root.title("Simple Tkinter Example")

# Create a label 
label = tk.Label(root, text="Hello, Tkinter!")
label.pack(pady=10)

# Create a button
button = tk.Button(root, text="Click Me", command=on_button_click)
button.pack(pady=5)

# Run the application
root.mainloop()