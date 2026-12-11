import json
import argparse
from pathlib import Path

FILE = Path("tasks.json")


def load_tasks():
    if FILE.exists():
        return json.loads(FILE.read_text(encoding="utf-8"))
    return []


def save_tasks(tasks):
    FILE.write_text(
        json.dumps(tasks, ensure_ascii=False, indent=4),
        encoding="utf-8"
    )


def add_task(tasks, title):
    task_id = max(
        (task["id"] for task in tasks), default=0
    ) + 1

    tasks.append({
        "id": task_id,
        "title": title,
        "done": False
    })
    save_tasks(tasks)
    print("Задача добавлена")


def show_tasks(tasks):
    if not tasks:
        print("Задач нет")
        return

    for task in tasks:
        status = "Выполнена" if task["done"] else "Активна"
        print(f'{task["id"]}. {task["title"]} [{status}]')


def complete_task(tasks, task_id):
    for task in tasks:
        if task["id"] == task_id:
            task["done"] = True
            save_tasks(tasks)
            print("Задача выполнена")
            return

    print("Задача не найдена")


def delete_task(tasks, task_id):
    for task in tasks:
        if task["id"] == task_id:
            tasks.remove(task)
            save_tasks(tasks)
            print("Задача удалена")
            return

    print("Задача не найдена")


def search_tasks(tasks, query):
    return [
        task for task in tasks
        if query.lower() in task["title"].lower()
    ]


def main():
    parser = argparse.ArgumentParser(
        description="Task Manager"
    )
    commands = parser.add_subparsers(
        dest="command", required=True
    )

    add = commands.add_parser("add")
    add.add_argument("title")

    listing = commands.add_parser("list")
    listing.add_argument(
        "--status",
        choices=["all", "done", "pending"],
        default="all"
    )

    done = commands.add_parser("done")
    done.add_argument("id", type=int)

    delete = commands.add_parser("delete")
    delete.add_argument("id", type=int)

    search = commands.add_parser("search")
    search.add_argument("query")

    args = parser.parse_args()
    tasks = load_tasks()

    if args.command == "add":
        add_task(tasks, args.title)

    elif args.command == "list":
        if args.status == "done":
            tasks = [t for t in tasks if t["done"]]
        elif args.status == "pending":
            tasks = [t for t in tasks if not t["done"]]
        show_tasks(tasks)

    elif args.command == "done":
        complete_task(tasks, args.id)

    elif args.command == "delete":
        delete_task(tasks, args.id)

    elif args.command == "search":
        show_tasks(search_tasks(tasks, args.query))


if __name__ == "__main__":
    main()
