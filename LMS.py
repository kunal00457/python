Inventory = {}

def add_items(items,quantity):
    if items in Inventory:
        Inventory[items] += quantity
    else:
        Inventory[items] = quantity
    print(f"Added {quantity} of {items}. Current quantity: {Inventory[items]}")

def remove_items(items):
    if items in Inventory:
        del Inventory[items]
        print(f"Remove {items} from Inventory.")
    else:
        print(f"{items} not found in Inventory.")

def update_quantity(items,quantity):
    if items in Inventory:
        Inventory[items] = quantity
        print(f"update {items} quantity to {quantity}.")
    else:
        print(f"{items} not found in Inventory.")
    
def display_inventory():
    if Inventory:
        print("Current Inventory : ")
        for items,quantity in Inventory.items():
           print(f"{items}:{quantity}")
    else:
        print("Inventory is empty.")

def main():
    while True:
        print("\nOptions:")
        print("1. Add Items") 
        print("2. Remove Items") 
        print("3. Update Quantity") 
        print("4. Display Items") 
        print("5. Exit")

        choice = input("Choose an optipon (1-5): ")

        if choice == '1':
            items = input("Enter the item name: ")
            quantity = int(input("Enter the quantity: "))
            add_items(items,quantity)
        elif choice == '2':
            items = input("Enter the item name: ")
            remove_items(items)
        elif choice == '3':
            items = input("Enter the item name: ")
            quantity = int(input("Enter the quantity: "))
            update_quantity(items,quantity)
        elif choice == '4':
            display_inventory()
        elif choice == '5':
            print("Exiting the program.")
            break
        else:
            print("Invalid Choice. Please choose again.")

if __name__ == "__main__":
    main()