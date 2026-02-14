
# Task: To-Do List Application
tasks = []

def show():
    if not tasks:
        print("Your to-do list is empty.")
    else:
        print("\nTo-Do List:")
        for i, task in enumerate(tasks, start=1):
            print(f"{i}. {task['task']} -  {task['status']}")
    print("\n")

def add():
    task_name = input("Enter task name: ")
    tasks.append({"task": task_name, "status": "pending"})
    print(f"Task '{task_name}' added successfully!\n")

def completetask():
    show()
    try:
        i = int(input("Enter the task index to mark as completed: "))
        if 1 <= i <= len(tasks):
            tasks[i - 1]['status'] = 'completed'
            print(f"Task '{tasks[i - 1]['task']}' marked as completed!\n")
        else:
            print("Invalid index!\n")
    except ValueError:
        print("Please enter a valid number.\n")

def delete():
    show()
    try:
        index = int(input("Enter the task index to delete: "))
        if 1 <= index <= len(tasks):
            removed_task = tasks.pop(index - 1)
            print(f"Task '{removed_task['task']}' deleted successfully!\n")
        else:
            print("Invalid index!\n")
    except ValueError:
        print("Please enter a valid number.\n")

def main():
    while True:
        print("====To-Do List App Menu====")
        print("1. Add a task")
        print("2. View all tasks")
        print("3. Mark completed task")
        print("4. Delete a task")
        print("5. Exit")
        
        choice = input("Enter your choice: ")
        if choice =='1':
            add()
        elif choice =='2':
            show()
        elif choice =='3':
            completetask()
        elif choice =='4':
            delete()
        elif choice =='5':
            print("Exit!")
            break
        else:
            print("Invalid choice! Please select a valid option.\n")

if __name__ == "__main__":
    main()
