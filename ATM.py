# Atm program in Python
# pip install numpy pandas matplotlib scikit.learn
def atm():
    id = 45663534
    pin = 5466
    name = "Akshat"
    balance = 0

    # taking input for card no 
    card_id = int(input("Enter Your Card ID: "))

    if card_id == id:
        user_pin = int(input("Enter ATM Pin: "))

        if user_pin == pin:
            print(f"User {name} Logged in Successfully!")

            while True:
                # Prompting user for task selection
                task = int(input("Select one [1]-Deposit [2]-Withdraw [3]-Check Balance [4]-Exit: "))

                if task ==1:
                    deposit_amount = int(input("Enter Amount you want to Deposit: "))
                    balance += deposit_amount
                    print("Successfully Depsoited.")

                elif task == 2:
                    withdraw_amount = int(input("Enter Amount you want to Withdraw: "))
                    if withdraw_amount <= balance:
                        balance -= withdraw_amount
                        print("Successfully Withdraw")
                    else:
                        print("Insufficient Funds!")
                
                elif task == 3:
                    print(f"Your Bank Balance: {balance}")

                elif task == 4:
                    print("Exiting...")
                    break

                else:
                    print("invalid Option, please try agin.")
            
        else:
            print("Incorrect Pin!")

    else:
        print("Card ID Not Found!")

# Running the ATM program
atm()