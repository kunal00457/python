import tkinter as tk
from tkinter import  messagebox

def show_selected_hobbies():
    selected_hobbies = []
    for index, var in enumerate(hobby_vars):
        if var.get():
            selected_hobbies.append(hobbies[index])

    messagebox.showinfo("Selected Hobbies", ", ".join(selected_hobbies) if selected_hobbies else "no "
    "hobbies selected.")

# Create the main window
root = tk.Tk()
root.title("Hobbies selected")

# List of hobbies
hobbies = ["Reading", "Travelling", "Cooking", "Gaming", "Gardening"]
hobby_vars = [] 

#Create checkboxes for each hobby
for hobby in hobbies:
    var = tk.BooleanVar()
    checkbox = tk.Checkbutton(root, text=hobby, variable=var)
    checkbox.pack(anchor="w")
    hobby_vars.append(var)

# Button to selected hobbies
submit_button = tk.Button(root, text="Show Selected Hobbies", command=show_selected_hobbies)
submit_button.pack()

# run the applications 
root.mainloop()