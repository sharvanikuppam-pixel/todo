import json
import os

TASKS_FILE = 'tasks.json'

def load_tasks():
    if not os.path.exists(TASKS_FILE):
        return []
    with open(TASKS_FILE, 'r') as file:
        try:
            return json.load(file)
        except json.JSONDecodeError:
            return []

def save_tasks(tasks):
    with open(TASKS_FILE, 'w') as file:
        json.dump(tasks, file, indent=4)

def add_task(tasks):
    print("\n--- Add Task ---")
    title = input("Enter task description: ").strip()
    if title:
        tasks.append({"title": title, "completed": False})
        save_tasks(tasks)
        print("Task added successfully!")
    else:
        print("Task description cannot be empty.")

def view_tasks(tasks):
    print("\n--- To-Do List ---")
    if not tasks:
        print("No tasks found.")
        return
    
    for idx, task in enumerate(tasks):
        status = "[X]" if task["completed"] else "[ ]"
        print(f"{idx + 1}. {status} {task['title']}")

def mark_completed(tasks):
    view_tasks(tasks)
    if not tasks:
        return
    
    try:
        task_num = int(input("\nEnter task number to mark as completed: ")) - 1
        if 0 <= task_num < len(tasks):
            if tasks[task_num]["completed"]:
                print("Task is already completed.")
            else:
                tasks[task_num]["completed"] = True
                save_tasks(tasks)
                print("Task marked as completed!")
        else:
            print("Invalid task number.")
    except ValueError:
        print("Please enter a valid number.")

def delete_task(tasks):
    view_tasks(tasks)
    if not tasks:
        return
    
    try:
        task_num = int(input("\nEnter task number to delete: ")) - 1
        if 0 <= task_num < len(tasks):
            deleted = tasks.pop(task_num)
            save_tasks(tasks)
            print(f"Task '{deleted['title']}' deleted successfully!")
        else:
            print("Invalid task number.")
    except ValueError:
        print("Please enter a valid number.")

def main():
    while True:
        print("\n=== To-Do List Manager ===")
        print("1. Add Task")
        print("2. View Tasks")
        print("3. Mark Task as Completed")
        print("4. Delete Task")
        print("5. Exit")
        
        choice = input("Choose an option (1-5): ").strip()
        
        tasks = load_tasks()
        
        if choice == '1':
            add_task(tasks)
        elif choice == '2':
            view_tasks(tasks)
        elif choice == '3':
            mark_completed(tasks)
        elif choice == '4':
            delete_task(tasks)
        elif choice == '5':
            print("Exiting To-Do List application. Goodbye!")
            break
        else:
            print("Invalid choice. Please try again.")

if __name__ == "__main__":
    # Change working directory to script directory so tasks.json is saved alongside the script
    os.chdir(os.path.dirname(os.path.abspath(__file__)))
    main()
