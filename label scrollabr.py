import tkinter as tk

def main():
    # Create the main window
    root = tk.Tk()
    root.title("ScrollBar Example")

    # Create a frame to hold the text widget and the scrollbar
    frame = tk.Frame(root)
    frame.pack(pady=10)

    # Create the text widget
    text_widget = tk.Text(frame, width=40 , height=10)
    text_widget.pack(side=tk.LEFT)

    # Create a Scrollbar and link it to text widget 
    scrollbar = tk.Scrollbar(frame, command=text_widget.yview)
    scrollbar.pack(side=tk.RIGHT, fill=tk.Y)

    # Configure the text widget to use the scrollbar
    text_widget.config(yscrollcommand=scrollbar.set)

    # Add some example text
    for i in range(50):
        text_widget.insert(tk.END, f"This is line {i + 1}\n")

    # Run the apllication
    root.mainloop()

if __name__ == "__main__":
    main()