import tkinter as tk
from tkinter import messagebox, simpledialog
import json
import os

# --------------------- File Utilities --------------------

def load_users():
    if not os.path.exists("users.json"):
        return()
    with open ("users.json", "r")as f:
        return json.load(f)
    
def save_users(users):
    with open("users.json", "w") as f:
        json.dump(users, f, indent = 4)

# --------------------- ATM OUt --------------------

class ATM:
    def __init__(self, start):
        self.start = start
        self.start.title("Python ATM")
        self.users = load_users()
        self.current_user = None
        self.login_screen()
    
    def clear_window(self):
        for widget in self.start.winfo_children():
            widget.destroy()

    def login_screen(self):
        self.clear_window()
        tk.Label(self.start, text="--- Python ATM ---", font = ("Arial", 16)).pack(pady = 10)

        tk.Button(self.start, text="Login", command = self.login_window, width = 20).pack(pady = 5)
        tk.Button(self.start, text="Create New User", command = self.create_user_window, width = 20).pack(pady = 5)
        tk.Button(self.start, text="Exit", command = self.start.quit, width = 20).pack(pady = 5)
    
    def login_window(self):
        username = simpledialog.askstring("Login", "Enter username: ").lower()
        pin = simpledialog.askstring("Login", "Enter PIN: ")

        if username in self.users and self.users[username]['pin'] == pin:
            self.current_user = username
            messagebox.showinfo("Success",f"Welcome, {username}!")
            self.dashboard()
        else:
            messagebox.showerror("Error","Incorrect Username or PIN.")

    def create_user_window(self):
        username = simpledialog.askstring("Create Username","Enter new username: ").lower()
        if not username:
            return
        if username in self.users:
            messagebox.showerror("Error","Username already exists!")
            return
        
        pin = simpledialog.askstring("Create User", "Set a 4-digit PIN: ")
        if not pin or not pin.isdigit() or len(pin) != 4:
            messagebox.showerror("Error", "PIN must be a 4-digit number.")
            return
        
        self.users[username] = {"pin": pin, "balance": 0.0}
        save_users(self.users)
        messagebox.showinfo("Success", f"User '{username}' created successfully!")

    def dashboard(self):
        self.clear_window()
        tk.Label(self.start, text=f"Welcome, {self.current_user}!", font = ("Arial", 14)).pack(pady = 10)

        tk.Button(self.start, text="Check_Balance", command = self.check_balance, width = 25).pack(pady = 5)
        tk.Button(self.start, text="Deposit", command = self.deposit, width = 25).pack(pady = 5)
        tk.Button(self.start, text="Withdraw", command = self.withdraw, width = 25).pack(pady = 5)
        tk.Button(self.start, text="Change Pin", command = self.change_pin, width = 25).pack(pady = 5)
        tk.Button(self.start, text="Logout", command = self.logout, width = 25).pack(pady = 5)

    def check_balance(self):
        balance = self.users[self.current_user]['balance']
        messagebox.showinfo("Balance", f"Your balance is: ${balance:.2f}")

    def deposit(self):
        try:
            amount = float(simpledialog.askstring("Deposit", "Enter amount to deposit: "))
            if amount <= 0:
                messagebox.showerror("Error", "Amount must be greater than zero.")
            else:
                self.users[self.current_user]['balance'] += amount
                save_users(self.users)
                messagebox.showinfo("Success",f"${amount:.2f} deposited successfully")
        except ValueError:
            messagebox.showerror("Error", "Invalid amount entered.")

    def withdraw(self):
        try:
            amount = float(simpledialog.askinteger("Withdraw", "Enter amount to withdraw:"))
            if 0 < amount <= self.users[self.current_user]['balance']:
                self.users[self.current_user]['balance'] -= amount
                save_users(self.users)
                messagebox.showinfo("Success", f"${amount:.2f} withdraw successfully.")
            else:
                messagebox.showerror("Error", "Isufficient balance or invalid amount.")
        except:
            messagebox.showerror("Error", "Invalid amount.")

    def change_pin(self):
        old_pin = simpledialog.askstring("Change PIN", "Enter current PIN: ")
        if self.users[self.current_user]['pin'] != old_pin:
            messagebox.showerror("Error", "Incorrect current PIN.")
            return
        
        new_pin = simpledialog.askstring("Change PIN", "Enter new 4-digit PIN: ")
        if new_pin and new_pin.isdigit() and len(new_pin) == 4:
            self.users[self.current_user]['pin'] = new_pin
            save_users(self.users)
            messagebox.showinfo("Success", "PIN changed successfully.")
        else:
            messagebox.showerror("Error", "Invalid PIN format.")

    def logout(self):
        self.current_user = None
        self.login_screen()


# --------------------- Run the App --------------------
if __name__ == "__main__":
    root = tk.Tk()
    app = ATM(root)
    root.geometry("400x450")
    root.mainloop()
