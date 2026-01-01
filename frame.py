import tkinter as tk

# Create the main window
root = tk.Tk()
root.title("Frame Example")

# Create a Frame
frame =tk.Frame(root, bg = "lightblue", borderwidth = 2, relief = "raised")
frame.pack(padx = 10, pady = 10, fill = "both", expand = True)

# Add label to the frame
label = tk.Label(frame, text = "This is a Frame", bg = "lightblue")
label.pack(pady = 20)

# Add the Button to the Frame
button = tk.Button(frame, text = "Click Me", command = lambda: print("Button Clicked!"))
button.pack(pady = 10)

# Create an entry widget to the frame
entry = tk.Entry(frame)
entry.pack(pady = 10)

# Start the main event loop
root.mainloop()