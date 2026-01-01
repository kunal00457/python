import tkinter as tk

def display_text():
    entered_text = entry.get()
    text_box.insert(tk.END, entered_text +"\n"+str(check_var.get()) + "\n"+ str(radio_var.get()) + "\n")

    # selected = "Selected" + str(check_var.get()) + ", " + str(radio_var.get())
    # text_box.insert(tk.END, label.config(text=selected) + "\n")

# Create the main window
root = tk.Tk()
root.title("Checkbutton and Radiobutton Example") 

# Variable for Checkbutton
check_var = tk.BooleanVar()

# Create a Checkbutton
checkbutton = tk.Checkbutton(root,text="Check me!", variable = check_var)
checkbutton.pack(pady=5)

# Variable for Radiobutton
radio_var = tk.IntVar()

# Create a Radiobutton
radiobutton1 = tk.Radiobutton(root,text="Option 1", value = 1, variable = radio_var)
radiobutton2 = tk.Radiobutton(root,text="Option 2", value = 2, variable = radio_var)

radiobutton1.pack(pady=5)
radiobutton2.pack(pady=5)

# Label to show the selection
label = tk.Label(root, text="")
label.pack(pady=10)

# Create a entry widget
entry = tk.Entry(root)
entry.pack(pady=10)

# Create a button to submit the entry
submit_button = tk.Button(root, text="Submit", command=display_text)
submit_button.pack(pady=10)

# Create a text box
text_box = tk.Text(root, height=10 , width=30)
text_box.pack(pady=10)

# Run the application
root.mainloop()