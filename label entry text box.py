import tkinter as tk

def display_text():
    entered_text = entry.get()
    text_box.insert(tk.END, entered_text + "\n")

# Create the main window
root = tk.Tk()
root.title("Enter your text example")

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