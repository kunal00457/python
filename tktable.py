import tkinter as tk

def display():
    for i in range(1,11):
        text_box.insert(tk.END,f"{int(number_entry.get())} x {i} = {int(number_entry.get()) * i}\n")

# Create the main window
root = tk.Tk()
root.title("Tkinter Table Example")

# Create a entry widget
number_entry = tk.Entry(root)
number_entry.pack(pady=20) 

# Create a button
simple_button = tk.Button(root, text="Display table", command=display) 
simple_button.pack(pady=20)

# Create a text box
text_box = tk.Text(root, height=10, width=30)
text_box.pack(pady=10)

# Run the application
root.mainloop()