class stack:
    def __init__(self):
        self.stack = []

    def push(self,item):
        self.stack.append(item)
        print(f"Pushed {item} to the stack.")

    def pop(self):
        if self.is_empty():
            print("stack underflow! Cannot popo from am empty stack.")
            return None
        item = self.stack.pop()
        print(f"Popped items: {item}")
        return item
    
    def peek(self):
        if self.is_empty():
            print("Stack is empty.")
            return None
        print(f"Top item is: {self.stack[-1]}")
        return self.stack[-1]
    
    def is_empty(self):
        return len(self.stack) == 0
    
    def size(self):
        print(f"stack size: {len(self.stack)}")
        return len(self.stack)
    
    def display(self):
        if self.is_empty():
            print("Stack is empty.")
        else:
            print("Stack elemnts(top to bottom): ")
            for item in reversed(self.stack):
                print(item)

def stack_menu():
    s = stack()
    while True:
        print("\n===== Stack Operation Menu =====")
        print("1. Push")
        print("2. Pop")
        print("3. Peek (Top elemnt)")
        print("4. Check if Stack is Empty")
        print("5. Display Stack")
        print("6. Stack Size")
        print("7. Exit")

        choice = input("Enter your choice (1-7): ")

        if choice == '1':
            item = input("Enter item to push: ")
            s.push(item)
        elif choice == '2':
            s.pop()
        elif choice == '3':
            s.peek()
        elif choice == '4':
            print("Stackis empty." if s.is_empty() else "Stack is not empty.")
        elif choice == '5':
            s.display()
        elif choice == '6':
            s.size()
        elif choice == '7':
            print("Exiting the program.")
            break
        else:
            print("Invalid chioce. Please try again.")

if __name__ == "__main__":
    stack_menu()