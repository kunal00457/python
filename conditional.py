# Conditional statements
# if Statements
# if-else statements

num=input("Enter any alphabel: ")

if num in ["a","e","i","o","u"]:
    print("The character is vowel")
else: 
    print('The character is constanant')

print('--------------------------------------------------')

# if elif else statements

units=int(input("Enter the units: "))
if(units >= 1 and units <= 600):
    print('Bill is nill.')
elif(units >= 601 and units <= 700):
    print('Bill amount: ',units *3)
elif(units >= 701 and units <= 800):
    print('Bill amount: ',units *4)
elif(units >= 801 and units <= 900):
    print('Bill amount: ',units *5)
else:
    print('Consumption is too high') 

print('--------------------------------------------------')

# Nested statements

x=int(input("The number x: "))
y=int(input("The number y: "))
z=int(input("The number z: "))

if(x>y):
    if(x>z): 
        print('X is greatest')
    else:
        print('Z is greatest')
else:
    if(y>z):
        print('Y is greatest')
    else:
        print('Z is greatest')

print('--------------------------------------------------')

# Teranry operator(Conditional Expression)

x=int(input("The number x is : "))

status= "Even" if x % 2 == 0 else "Odd"
print(status)