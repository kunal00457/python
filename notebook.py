import tkinter as tk
from tkinter import ttk

def create_notebook():
    # Create the main window
    root = tk.Tk()
    root.title("Notebook Example")

    # Create a notebook widget
    notebook = ttk.Notebook(root)

    # Create frames for eacgh tab
    frame1 = ttk.Frame(notebook)
    frame2 = ttk.Frame(notebook)
    frame3 = ttk.Frame(notebook)

    # Add frames to the notebook with tab title
    notebook.add(frame1, text="Tab 1")
    notebook.add(frame2, text="Tab 2")
    notebook.add(frame3, text="Tab 3") 

    # Popularity the first tab
    label1 = tk.Label(frame1, text="Context of Tab 1")
    label1.pack(padx=20, pady=20)

    # Popularity the second tab
    label2 = tk.Label(frame2, text="Context of Tab 2")
    label2.pack(padx=20, pady=20)

    # Popularity the third tab
    label3 = tk.Label(frame3, text="Context of Tab 3")
    label3.pack(padx=20, pady=20)

    # Pack the notebook widget
    notebook.pack(expand=True, fill="both")

    # Run the application
    root.mainloop()

if __name__ == "__main__":
    create_notebook()