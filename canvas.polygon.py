import tkinter as tk

# Create the main window
root = tk.Tk()
root.title("Triangle Example")

# Create a Canvas
canvas = tk.Canvas(root,height= 400, width=500)
canvas.pack()

# DEfine the points for the polygon(Triangle in this case)
points = [150, 100,    # Top vertex
          100, 200,    # Bottom left vertex 
          200, 200]    # Bottom right vertex 

# Draw the polygon
canvas.create_polygon(points, fill="blue", outline="black", width=4)

# Run the application
root.mainloop()