menu={
    "Pasta": 80,
    "Burger": 50,
    "Pizza":250,
    "Soft Drinks":75,
    "Cold Coffee":90,
    "Ice cfeam":65
}
print("Welcome to the Python Restaurant")
print(" Pasta: 80 RS\n Burger: 50 RS\n Pizza: 250 RS\n Soft drinks: 75 RS\n Cold Coffee: 90 RS\n Ice cream: 65 RS")

orderitems=0

while True:
    i=input("Enter the item you wnat to order: ")
    if i in menu:
        orderitems += menu[i]
        print(f"Yor item {i} has been added to your order ")
    else:
        print("Soory,we do not have this in our itmes.")

    another_order=input("Do you eant to add another order? yes/no: ")
    if another_order.lower() !='yes':
        break

print(f"The total amount pay is {orderitems} Rs")
