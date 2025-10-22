# Simple CLI To-Do App with Persistent Storage

# File name to store tasks
FILENAME = "tasks.txt"

# Load tasks from file
def load_tasks():
    tasks = []
    try:
        with open(FILENAME, "r") as file:
            for line in file:
                tasks.append(line.strip())
    except FileNotFoundError:
        pass  # If file doesn't exist yet
    return tasks

# Save tasks to file
def save_tasks(tasks):
    with open(FILENAME, "w") as file:
        for task in tasks:
            file.write(task + "\n")

# Display all tasks
def view_tasks(tasks):
    if not tasks:
        print("\n✅ No tasks available.\n")
    else:
        print("\n📝 Your Tasks:")
        for i, task in enumerate(tasks, 1):
            print(f"{i}. {task}")
        print()

# Add a new task
def add_task(tasks):
    task = input("Enter new task: ").strip()
    if task:
        tasks.append(task)
        save_tasks(tasks)
        print("✔️ Task added successfully!\n")
    else:
        print("⚠️ Task cannot be empty!\n")

# Remove a task
def remove_task(tasks):
    view_tasks(tasks)
    if tasks:
        try:
            task_num = int(input("Enter task number to remove: "))
            if 1 <= task_num <= len(tasks):
                removed = tasks.pop(task_num - 1)
                save_tasks(tasks)
                print(f"🗑️ Removed task: '{removed}'\n")
            else:
                print("⚠️ Invalid task number!\n")
        except ValueError:
            print("⚠️ Please enter a valid number!\n")

# Main menu loop
def main():
    tasks = load_tasks()
    while True:
        print("===== To-Do List Menu =====")
        print("1. View Tasks")
        print("2. Add Task")
        print("3. Remove Task")
        print("4. Exit")

        choice = input("Choose an option (1-4): ")

        if choice == "1":
            view_tasks(tasks)
        elif choice == "2":
            add_task(tasks)
        elif choice == "3":
            remove_task(tasks)
        elif choice == "4":
            print("👋 Exiting... Tasks saved. Goodbye!")
            break
        else:
            print("⚠️ Invalid choice! Please try again.\n")

# Run the program
if __name__ == "__main__":
    main()
