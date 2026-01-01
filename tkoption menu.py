import tkinter as tk

def show_selction():
    selected_value = variable.get()
    print(f"Selected: {selected_value}")

# Create the main window
root = tk.Tk()
root.title("Dropdown Example")

# Create a tkinter variable
variable = tk.StringVar(root)
variable.set("Select an option") # Default Value

# Create an Optionmenu
option = ["Option 1","Option 2","Option 3","Option 4"]
dropdowm = tk.OptionMenu(root, variable , *option)
dropdowm.pack(pady=10)

# Button to show the selected value
button = tk.Button(root, text="Show Selection", command= show_selction)
button.pack(pady= 10)

# Run the application
root.mainloop()