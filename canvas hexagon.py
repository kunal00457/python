import tkinter as tk
import math

# Function to calculate hexagon
def hexagonn_points(center_x,center_y,size):
    ponits = []
    for i in range(6):
        angle = math.radians(60 * i) # 60 degree for hexagon
        x = center_x + size * math.cos(angle)
        y = center_y + size * math.sin(angle)
        ponits.extend((x,y))
    return ponits

# Create the main window
root = tk.Tk()
root.title("Hexagon Example")

# Create a canvas
canvas = tk.Canvas(root,height = 400, width = 500)
canvas.pack()

# Center and size of Hexagon
center_x = 250
center_y = 250
size = 150

# Gets the points for the Hexagon
points = hexagonn_points(center_x, center_y , size)

# Draw the Hexagon
canvas.create_polygon(points, fill= "green",outline= "Black", width= 5 )

# Run the application
root.mainloop()