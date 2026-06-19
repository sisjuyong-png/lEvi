import sys
import json
import os

TASKS_FILE = "tasks.json"

def load_tasks(filename=TASKS_FILE):
    if not os.path.exists(filename):
        return []
    with open(filename, "r") as f:
        try:
            return json.load(f)
        except json.JSONDecodeError:
            return []

def save_tasks(tasks, filename=TASKS_FILE):
    with open(filename, "w") as f:
        json.dump(tasks, f, indent=4)

def add_task(task, filename=TASKS_FILE):
    tasks = load_tasks(filename)
    tasks.append({"task": task, "completed": False})
    save_tasks(tasks, filename)
    print(f"Added task: {task}")

def list_tasks(filename=TASKS_FILE):
    tasks = load_tasks(filename)
    if not tasks:
        print("No tasks found.")
        return
    for i, task in enumerate(tasks):
        status = "[x]" if task["completed"] else "[ ]"
        print(f"{i + 1}. {status} {task['task']}")

def delete_task(index, filename=TASKS_FILE):
    if index < 1:
        print("Invalid task index.")
        return
    tasks = load_tasks(filename)
    try:
        removed = tasks.pop(index - 1)
        save_tasks(tasks, filename)
        print(f"Deleted task: {removed['task']}")
    except IndexError:
        print("Invalid task index.")

def main():
    if len(sys.argv) < 2:
        print("Usage: python todo.py [add|list|delete] [args]")
        return

    command = sys.argv[1].lower()

    if command == "add":
        if len(sys.argv) < 3:
            print("Usage: python todo.py add <task>")
        else:
            add_task(" ".join(sys.argv[2:]))
    elif command == "list":
        list_tasks()
    elif command == "delete":
        if len(sys.argv) < 3:
            print("Usage: python todo.py delete <index>")
        else:
            try:
                delete_task(int(sys.argv[2]))
            except ValueError:
                print("Index must be a number.")
    else:
        print(f"Unknown command: {command}")

if __name__ == "__main__":
    main()
