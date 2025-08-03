#Python To Do List Application

tasks = []

def Add_Tasks():
    task = input("Enter a task to add: ")
    tasks.append(task)
    print(f'"{task}" has been added.')

def Delete_tasks():
    task = input("Enter the exact task to delete: ")
    if task in tasks:
        tasks.remove(task)
        print(f'"{task}" has been deleted')
    else:
        print("Task not found.")

def View_Tasks():
    if not tasks:
        print("Your task list is empty")
    else:
        print("Your tasks:")
        for idx, task in enumerate(tasks, 1):
            print(f"{idx}. {task}")

def Quit_Application():
    print("Thanks for using the To Do List Application.")
    print("Goodbye!")

def Menu():
    while True:
        print("\n--- To Do List Menu ---")
        print("1. Add a task")
        print("2. Delete a task")
        print("3. View tasks")
        print("4. Quit")

        choice = input("Please enter your choice (1-4): ")

        if choice == '1':
            Add_Tasks()
        elif choice == '2':
            Delete_tasks()
        elif choice == '3':
            View_Tasks()
        elif choice == '4':
            Quit_Application()
            break
        else:
            print("Invalid choice, please try again.")

Menu()
