def demo():
    print("Kunal")

demo()
demo()

def add(a=45,b=89):
    print(f"Addition: {a+b}")

add(34,66)

def sub(a,b):
    return a-b

print(f"Subtraction: {sub(34,21)}")

def product(a=25,b=4):
    print(f"Product: {a*b}")

product(453,234)
product()

def div(a,b):
    print(f"Division: {a/b}")

div(42344,2243)

def table():
    tab=int(input('Enter any number: '))
    for i in range(1,11,1):
        print(tab,('x'),i,('='),tab*i)
    
table()

def factorial():
    sum=5
    fact=1
    for i in range(1,sum+1,1):
        fact*=i
        print(('x'),i,end=" ")
    print('=',fact)

factorial()

#ATM Machine
bal=300000
cardno=int(input("Enter card number: "))
if(cardno==6564):
    pin=int(input("Enter pin number: "))
    if(pin==765):
        while True:
            print("----------------------------------")
            print("\t A.T.M Machine\t")
            print("----------------------------------")
            print("Press 1 to withdraw money")
            print("Press 2 to deposit money")
            print("Press 3 to check balance")
            print("Press 4 to exit")
            choice=int(input("Enter your choice: "))
            if choice == 1:
                wd=int(input("Enter amount to withdraw: "))
                bal-=wd
            elif choice == 2:
                dp=int(input("Enter amount to deposit: "))
                bal+=dp
            elif choice == 3:
                print(f"Balnace: {bal}")
            else:
                print("Exit")
                break
    else:
        print("Pin is incorrect.")
else:
    print("Card is invalid.")