import tkinter as tk

def main():
    # Create the main window
    root =  tk.Tk()
    root.title("PhotoImage Example")

    # Load the image
    image = tk.PhotoImage(file= "Image1.png") 

    # Create a label to display image
    label = tk.Label(root, image=image)
    label.pack(pady= 10)

    # Run the application
    root.mainloop()

if __name__ == "__main__":
    main()