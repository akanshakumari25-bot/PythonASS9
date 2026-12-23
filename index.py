
tasks = []

def add_task():
    task = input("Enter your task: ")
    tasks.append(task)
    print("Task added successfully!")


def view_tasks():
    if len(tasks) == 0:
        print("No tasks available")

    else:
        for i in range(len(tasks)):
            print(i + 1, tasks[i])


def delete_task():
    view_tasks()

    if len(tasks) > 0:
        num = int(input("Enter task number to delete: "))

        if num >= 1 and num <= len(tasks):
            tasks.pop(num - 1)
            print("Task deleted successfully!")
        else:
            print("Invalid task number")


while True:
    print("\n--- TODO APP ---")
    print("1. Add Task")
    print("2. View Tasks")
    print("3. Delete Task")
    print("4. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        add_task()

    elif choice == "2":
        view_tasks()

    elif choice == "3":
        delete_task()

    elif choice == "4":
        print("Thank you for using Todo App!")
        break

    else:
        print("Invalid choice")
