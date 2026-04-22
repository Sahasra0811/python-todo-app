tasks = []

def load_tasks():
    try:
        with open("tasks.txt", "r") as file:
            for line in file:
                tasks.append(line.strip())
    except FileNotFoundError:
        pass

def save_tasks():
    with open("tasks.txt", "w") as file:
        for task in tasks:
            file.write(task + "\n")

def show_tasks():
    if len(tasks) == 0:
        print("\nNo tasks available.")
    else:
        print("\nYour Tasks:")
        for i in range(len(tasks)):
            print(f"{i+1}. {tasks[i]}")

def add_task():
    task = input("\nEnter task: ")
    if task.strip() == "":
        print("Task cannot be empty!")
        return
    tasks.append(task)
    save_tasks()
    print("Task added successfully!")

def delete_task():
    show_tasks()
    try:
        num = int(input("\nEnter task number to delete: "))
        if num < 1 or num > len(tasks):
            print("Invalid number!")
            return
        removed = tasks.pop(num - 1)
        save_tasks()
        print(f"Deleted: {removed}")
    except ValueError:
        print("Please enter a valid number!")

def main():
    load_tasks()
    
    while True:
        print("\n==== TODO MENU ====")
        print("1. View Tasks")
        print("2. Add Task")
        print("3. Delete Task")
        print("4. Exit")

        choice = input("Enter choice: ")

        if choice == "1":
            show_tasks()
        elif choice == "2":
            add_task()
        elif choice == "3":
            delete_task()
        elif choice == "4":
            print("Exiting... Goodbye!")
            break
        else:
            print("Invalid choice, try again!")

main()