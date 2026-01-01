import tkinter as tk

def display():
    Total = int(sub_entry1.get()) + int(sub_entry2.get()) + int(sub_entry3.get()) + int(sub_entry4.get()) + int(sub_entry5.get())
    Avg = Total/5
    if Avg < 100 and Avg > 90:
        grade="A"
    elif Avg < 90 and Avg > 80:
        grade="B"
    elif Avg < 80 and Avg > 70:
        grade="C"
    elif Avg < 70 and Avg > 60:
        grade="D"
    elif Avg < 60 and Avg > 50:
        grade="E"    
    elif Avg < 50 and Avg > 40:
        grade="F"
    text_box.insert(tk.END,f"Total: {Total} \nAverage: {Avg} \nGrade: {grade}")

# Create the main window
root = tk.Tk()
root.title("Tkinter Table Example")

# Cretae a Label
label1 = tk.Label(root,text="Math")
label1.pack(pady=20)
sub_entry1 = tk.Entry(root)
sub_entry1.pack(pady=20) 

label2 = tk.Label(root,text="Sci")
label2.pack(pady=20)
sub_entry2 = tk.Entry(root)
sub_entry2.pack(pady=20) 

label3 = tk.Label(root,text="Geo")
label3.pack(pady=20)
sub_entry3 = tk.Entry(root)
sub_entry3.pack(pady=20) 

label4 = tk.Label(root,text="Eng")
label4.pack(pady=20)
sub_entry4 = tk.Entry(root)
sub_entry4.pack(pady=20) 

label5 = tk.Label(root,text="His")
label5.pack(pady=20)
sub_entry5 = tk.Entry(root)
sub_entry5.pack(pady=20) 

# Create a button
simple_button = tk.Button(root, text="Display total/Average", command=display) 
simple_button.pack(pady=20)

# Create a text box
text_box = tk.Text(root, height=10, width=30)
text_box.pack(pady=10)

# Run the application
root.mainloop()