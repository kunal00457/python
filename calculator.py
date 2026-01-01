def calculate():
    while True:
        try:
            num1 = float(input("Enter First Number: "))
            operator = input("Enter Operator (+, -, *, /): ")
            num2 = float(input("Enter Second Number: "))

            if operator == "+":
                print("Result: ", num1 + num2)
            elif operator == "-":
                print("Result: ", num1 - num2)
            elif operator == "*":
                print("Result: ", num1 * num2)
            elif operator == "/":
                print("Result: ", num1 / num2 if num2 != 0 else "Cannot divided by zero")
            else:
                print("Inavlid Operator!")
            
        except ValueError:
            print("Inavlid input, please enter numbers.")

        again = input("Do you eant to calculate again? (yes/no): ").lower()
        if again != "yes":
            break


calculate() 