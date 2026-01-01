import tkinter as tk

def show_selection():
    selected = "Selected" + str(check_var.get()) + ", " + str(radio_var.get())
    label.config(text=selected)

# Create the main window
root = tk.Tk()
root.title("Checkbutton and Radiobutton Example") 

# Variable for Checkbutton
check_var = tk.BooleanVar()

# Create a Checkbutton
checkbutton = tk.Checkbutton(root,text="Check me!", variable = check_var , command=show_selection)
checkbutton.pack(pady=5)

# Variable for Radiobutton
radio_var = tk.IntVar()

# Create a Radiobutton
radiobutton1 = tk.Radiobutton(root,text="Option 1", value = 1, variable = radio_var, command=show_selection)
radiobutton2 = tk.Radiobutton(root,text="Option 2", value = 2, variable = radio_var, command=show_selection)

radiobutton1.pack(pady=5)
radiobutton2.pack(pady=5)

# Label to show the selection
label = tk.Label(root, text="")
label.pack(pady=10)

# Run the application
root.mainloop()