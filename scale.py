import tkinter as tk

def display_value(value):
    label.config(text=f"Selected Value: {value}")

# Create the main window
root = tk.Tk()
root.title("Scale Widget Example")

# Create a Label to display the selected value
label = tk.Label(root, text="Selected Value: 0")
label.pack(pady=10)

# Create a Sacle Widget
scale = tk.Scale(root, from_=0 , to=100, orient="horizontal") # Command=display_value
scale.pack(pady=20)

# Create a button to get the current value
button = tk.Button(root, text="Get Value", command=lambda: display_value(scale.get()))
button.pack(pady=10)

# Start the main event loop
root.mainloop()