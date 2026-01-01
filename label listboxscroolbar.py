import tkinter as tk

# Create the main window
root = tk.Tk()
root.title("Scroll Bar")

# Create a list box
listbox = tk.Listbox(root, height=10 , width=50)
for items in ["Items 1","Items 2","Items 3","Items 4","Items 5","Items 6","Items 7","Items 8","Items 9",
              "Items 10","Items 11","Items 12",]:
    listbox.insert(tk.END, items)

listbox.pack(side= tk.LEFT, padx=5)

# Create a ScrollBar
scrollbar = tk.Scrollbar(root)
scrollbar.pack(side=tk.RIGHT, fill=tk.Y)

# Attach the scrollbar to listbox
listbox.config(yscrollcommand=scrollbar.set)
scrollbar.config(command=listbox.yview)

# Run the application
root.mainloop()