import tkinter as tk
def create_colored_border(widget, border_color, border_width):
    """Wrap a widget with a frame to stimula a colored border."""
    frame = tk.Frame(root, bg=border_color, bd=border_width)
    frame.pack(padx=10, pady=10)
    widget.pack(padx=10, pady=10, in_=frame) # Pack the widget inside the frame 

# Create The main window
root = tk.Tk()
root.title("Tkinter Colored Border Example")

# Create a label
label = tk.Label(root, text="This is a Label", bg="lightblue")
create_colored_border(label, border_color="red", border_width=10)

# Create an entry and stimulate a colored border
entry = tk.Entry(root, bg="lightyellow")
create_colored_border(entry, border_color="green", border_width=10)

# Create a button and stimluate a colored border  
button = tk.Button(root, text="Click me", bg="lightgreen")
create_colored_border(button, border_color="red", border_width=10)

# Run the applicatin
root.mainloop()