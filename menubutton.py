import tkinter as tk

def option_selected(option):
    label.config(text=f"You Selected: {option} ")

# Create the main wiondow
root = tk.Tk()
root.title("Menu Button Example")

# Create a label to display the selected option
label = tk.Label(root, text = "Select An Option")
label.pack(pady = 10)

# Create a Menu Button
menubutton = tk.Menubutton(root, text = "Options", relief = tk.RAISED)
menubutton.pack(padx = 20, pady = 20)

# Create a Menu for the MenuButton
menu = tk.Menu(menubutton, tearoff = 0)
menu.add_command(label = "Option 1", command = lambda: option_selected("option 1"))
menu.add_command(label = "Option 2", command = lambda: option_selected("Option 2"))
menu.add_command(label = "Option 3", command = lambda: option_selected("Option 3"))

# Configure the Menu Button to display the menu
menubutton ['menu'] = menu

# Start the main event loop
root.mainloop()