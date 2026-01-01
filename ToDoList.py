tasks = []

def add_task(task):
    tasks.append(task)
    print("Task Added!")

def view_task():
    if tasks:
        for i, task in enumerate(tasks, 1):
            print(f"{i}. {tasks}")
        else:
            print("No Tasks Yet!")

def remove_task(task_num):
    if 0 < task_num <= len(tasks):
        remove = tasks.pop(task_num - 1)
        print(f"Removed: {remove}")
    else:
        print("Invalid Task Number!")

while True:
    action = input("Enter 'add', 'view', 'remove', or 'quit': ").strip().lower()
    if action == "add":
        task = input("Enter task: ")
        add_task(task)
    elif action == "view":
        view_task()
    elif action == "remove":
        view_task()
        task_num = int(input("Enter task number to remove: "))
        remove_task(task_num)
    elif action == "quit":
        break
    else:
        print("Invalid Command")