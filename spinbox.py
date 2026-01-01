import tkinter as tk

def show_value():
    selected_value = spinbox.get()
    label.config(text=f"Selected Value: {selected_value}")

# Create the main window
root = tk.Tk()
root.title("Spinbox Example")

# Create a label to dispaly the selected value
label = tk.Label(root, text="Selected Value: 0")
label.pack(pady = 10)

# Creat a spinbox widget
spinbox = tk.Spinbox(root, from_= 0, to= 100, increment= 1)
spinbox.pack(padx= 20, pady=20)

# Create a button to display the current value
button = tk.Button(root, text="Show Value", command= show_value)
button.pack(pady=10)

# Start the main event loop
root.mainloop()