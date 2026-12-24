import argparse
import json
from datetime import date
from pathlib import Path

TASKS_FILE = Path(__file__).with_name("tasks.json")


def load_tasks():
    if not TASKS_FILE.exists():
        return []

    with open(TASKS_FILE, "r") as file:
        return json.load(file)


def save_tasks(tasks):
    with open(TASKS_FILE, "w") as file:
        json.dump(tasks, file, indent=4)


def add_task(title, due_date=None):
    if due_date:
        date.fromisoformat(due_date)

    tasks = load_tasks()

    new_id = max((task["id"] for task in tasks), default=0) + 1

    task = {
        "id": new_id,
        "title": title,
        "status": "pending",
        "due_date": due_date
    }

    tasks.append(task)
    save_tasks(tasks)

    return task


def list_tasks(status=None, due_before=None):
    if due_before:
        date.fromisoformat(due_before)

    tasks = load_tasks()

    if status:
        tasks = [t for t in tasks if t["status"] == status]

    if due_before:
        tasks = [
            t for t in tasks
            if t["due_date"] and t["due_date"] <= due_before
        ]

    return tasks


def complete_task(task_id):
    tasks = load_tasks()

    for task in tasks:
        if task["id"] == task_id:
            task["status"] = "completed"
            save_tasks(tasks)
            return True

    return False


def delete_task(task_id):
    tasks = load_tasks()
    updated = [t for t in tasks if t["id"] != task_id]

    if len(updated) == len(tasks):
        return False

    save_tasks(updated)
    return True


def main():
    parser = argparse.ArgumentParser(
        description="A simple command-line task manager"
    )

    subparsers = parser.add_subparsers(
        dest="command",
        required=True
    )

    add_parser = subparsers.add_parser("add")
    add_parser.add_argument("--title", required=True)
    add_parser.add_argument("--due")

    list_parser = subparsers.add_parser("list")
    list_parser.add_argument(
        "--status",
        choices=["pending", "completed"]
    )
    list_parser.add_argument("--due-before")

    done_parser = subparsers.add_parser("done")
    done_parser.add_argument("id", type=int)

    delete_parser = subparsers.add_parser("delete")
    delete_parser.add_argument("id", type=int)

    args = parser.parse_args()

    if args.command == "add":
        task = add_task(args.title, args.due)
        print(f"Task added successfully! ID: {task['id']}")

    elif args.command == "list":
        tasks = list_tasks(args.status, args.due_before)

        if not tasks:
            print("No tasks found.")
        else:
            for task in tasks:
                print(
                    f"{task['id']}. {task['title']} | "
                    f"{task['status']} | {task['due_date']}"
                )

    elif args.command == "done":
        if complete_task(args.id):
            print("Task marked as completed!")
        else:
            print("Task not found.")

    elif args.command == "delete":
        if delete_task(args.id):
            print("Task deleted successfully!")
        else:
            print("Task not found.")


if __name__ == "__main__":
    main()