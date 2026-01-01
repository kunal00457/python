import tkinter as tk

# Create the main window
root = tk.Tk()
root.title("Canvas Drawing")

# Create a Canvas
canvas = tk.Canvas(root,width=400 ,height= 400)
canvas.pack()

points = [350, 300,    # Top vertex
          300, 400,    # Bottom left vertex 
          400, 400]    # Bottom right vertex 


# Draw a rectangle
canvas.create_oval(50,50,150,150,fill="blue")
canvas.create_rectangle(100,100,200,200,fill="red")
canvas.create_oval(150,150,250,250,fill="yellow")
canvas.create_rectangle(200,200,300,300,fill="green")
canvas.create_oval(250,250,350,350,fill="orange")
canvas.create_polygon(points, fill="grey", outline="black", width=4)

# Run the apllication
root.mainloop()