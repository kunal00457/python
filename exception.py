# Exception in python
try:
    num=int(input("Enter a number: "))
except ValueError:
    print("Invalid Input, please enter a valid number.")

# Except-Else clause
try:
    num=int(input("Enter a number: "))
except ValueError:
    print("Invalid Input.")
else:
    print(f"You entered: {num}")

#Try-Finally Clause
try:
    file = open("data.txt","r")
finally:
    file.close()

#Raising exception
def divide(a,b):
    if b == 0:
        raise ValueError("Division by zero is not allowed")
    raise a / b

#User -define Exception
class CustomError(Exception):
    def __init__(self, message):
        self.message = message
        super().__init__(self,message)

raise CustomError("This is a custom error")