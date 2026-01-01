# ATM Program in Python with multiple User Support

# User data stored in a dictionary
users = {
    192830291: {"pin": 5105, "name": "Akasht", "balance": 0},
    123456789: {"pin": 1234, "name": "Priya", "balance": 5000},
    987654321: {"pin": 9999, "name": "Rahul", "balance": 10000}
}

def atm():
    print("\n=== Welcome to the ATM ===")

    try:
        card_id = int(input("Enter your Card ID: "))
    except ValueError:
        print("Invalid input! Card Id must be numeric.")
        return

    if card_id in users:
        user = users[card_id]
        attempts = 3

        while attempts > 0:
            try:
                entered_pin = int(input("Enter ATM PIN: "))
            except ValueError:
                print("Invalid inpur! PIN must be numeric.")
                continue

            if entered_pin == user["pin"]:
                print(f"\n User {user ['name']} Logged In Successfully!")
                break
            else:
                attempts -= 1
                print(f" Incorrect PIN! Attempts left: {attempts}")
        else:
            print("Too many incorrect attempts. Card Blocked.")

        # Logged in,now show the menu

        while True:
            print("\nChoose an option: ")
            print("[1] Deposit")
            print("[2] Withdraw")
            print("[3] Check Balance")
            print("[4] Exit")

            try:
                choice = int(input("Enter your choice: "))
            except ValueError:
                print("Invalid input! Please enter a number between 1-4.")
                continue

            if choice == 1:
                try:
                    amount = int(input("Enter amount to deposit: "))
                    if amount <= 0:
                        print("Amount must be greater than 0.")
                        continue
                    user["balance"] += amount
                    print(f"Successfully deposited. New Balance: ${user['balance']}")
                except ValueError:
                    print("Invalid amount!")

            elif choice == 2:
                try:
                    amount = int(input("Enter amount to withdraw: "))
                    if amount <= 0:
                        print("Amount must be greater than 0.")
                        continue
                    if amount <= user["balance"]:
                        user["balance"] -= amount
                        print(f"Successfully withdraw. New Balance: ${user['balance']}")
                    else:
                        print(" Insufficient Funds!")
                except ValueError:
                    print("Invalid amount!")

            elif choice == 3:
                print(f" Your current balance is: ${user['balance']}")

            elif choice == 4:
                print(" EXiting... Thank you for using the ATM.")
                break

            else:
                print("Invalid option. Please Choose between 1 and 4.")
        
    else:
        print("Card ID not found!")

# RUn the program
atm()