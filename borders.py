import tkinter as tk

# Crete the main window
root = tk.Tk()
root.title("Border example")

# Create a label with border
label = tk.Label(root,text="This is a Label", bd=10, relief="raised")
label.pack(padx=10, pady=10)

# Create an entry widget with a  border
entry = tk.Entry(root, bd=10, relief="sunken")
entry.pack(padx=10, pady=10)

# Create a button with a border
button = tk.Button(root,text="Click me", bd=10, relief="groove")
button.pack(padx=10, pady=10)

# Create a frame with a border
frame = tk.Frame(root, bd=10, relief="ridge")
frame.pack(padx=10, pady=10)

# Add a label inside a frame
frame_label = tk.Label(frame, text="This is inside a frame", bd=10, relief="flat")
frame_label.pack(padx=10, pady=10)

# Run the application 
root.mainloop()


"""
    Common style border includes :

    flat: NO border.
    raised: A raised border.
    sunken: A sunken border.
    groove: A 3D grooved border
    ridge: A 3D ridged border
    solid: A solid border
"""