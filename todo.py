# Simple To-Do List Application
# Maximum 8 tasks allowed

tasks = []  # List to store tasks (each task is a dictionary)

# Function to add a new task
def add_task():
    if len(tasks) >= 8:
        print("You have reached the maximum limit of 8 tasks.")
        return
    task_name = input("Enter the task: ")
    tasks.append({"task": task_name, "done": False})
    print(f"Task '{task_name}' added successfully!")

# Function to view all tasks
def view_tasks():
    if not tasks:
        print("No tasks available.")
        return
    print("\nYour Tasks:")
    for idx, task in enumerate(tasks, start=1):
        status = "Done" if task["done"] else "Pending"
        print(f"{idx}. {task['task']} - {status}")
    print()

# Function to update a task
def update_task():
    view_tasks()
    if not tasks:
        return
    try:
        task_no = int(input("Enter the task number to update: "))
        if 1 <= task_no <= len(tasks):
            new_task = input("Enter the new task description: ")
            tasks[task_no - 1]["task"] = new_task
            print("Task updated successfully!")
        else:
            print("Invalid task number.")
    except ValueError:
        print("Please enter a valid number.")

# Function to delete a task
def delete_task():
    view_tasks()
    if not tasks:
        return
    try:
        task_no = int(input("Enter the task number to delete: "))
        if 1 <= task_no <= len(tasks):
            removed_task = tasks.pop(task_no - 1)
            print(f"Task '{removed_task['task']}' deleted successfully!")
        else:
            print("Invalid task number.")
    except ValueError:
        print("Please enter a valid number.")

# Function to mark a task as done
def mark_done():
    view_tasks()
    if not tasks:
        return
    try:
        task_no = int(input("Enter the task number to mark as done: "))
        if 1 <= task_no <= len(tasks):
            tasks[task_no - 1]["done"] = True
            print(f"Task '{tasks[task_no - 1]['task']}' marked as done!")
        else:
            print("Invalid task number.")
    except ValueError:
        print("Please enter a valid number.")

# Main loop
def main():
    while True:
        print("\n--- To-Do List Menu ---")
        print("1. Add Task")
        print("2. View Tasks")
        print("3. Update Task")
        print("4. Delete Task")
        print("5. Mark Task as Done")
        print("6. Exit")

        choice = input("Enter your choice (1-6): ")
        if choice == "1":
            add_task()
        elif choice == "2":
            view_tasks()
        elif choice == "3":
            update_task()
        elif choice == "4":
            delete_task()
        elif choice == "5":
            mark_done()
        elif choice == "6":
            print("Exiting To-Do List. Goodbye!")
            break
        else:
            print("Invalid choice! Please enter 1-6.")

if __name__ == "__main__":
    main()
