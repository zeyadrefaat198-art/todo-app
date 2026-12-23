import json
import os
from datetime import datetime

FILE = "tasks.json"

def load():
    if not os.path.exists(FILE):
        return []
    with open(FILE, "r", encoding="utf-8") as f:
        return json.load(f)

def save(tasks):
    with open(FILE, "w", encoding="utf-8") as f:
        json.dump(tasks, f, ensure_ascii=False, indent=2)

def show(tasks):
    if not tasks:
        print("No tasks yet.")
        return
    for i, t in enumerate(tasks, 1):
        mark = "[x]" if t["done"] else "[ ]"
        due = f" (due: {t['due']})" if t.get("due") else ""
        print(f"{i}. {mark} {t['title']}{due}")

def valid_date(text):
    try:
        datetime.strptime(text, "%Y-%m-%d")
        return True
    except ValueError:
        return False

def main():
    tasks = load()
    while True:
        print("\n1) Show tasks")
        print("2) Add task")
        print("3) Mark task as done")
        print("4) Delete task")
        print("0) Exit")
        choice = input("Choose: ").strip()

        if choice == "1":
            show(tasks)
        elif choice == "2":
            title = input("Task name: ").strip()
            if not title:
                continue
            due = input("Due date (YYYY-MM-DD) or leave empty: ").strip()
            if due and not valid_date(due):
                print("Invalid date. Task added without a due date.")
                due = ""
            tasks.append({"title": title, "done": False, "due": due})
            save(tasks)
            print("Task added.")
        elif choice == "3":
            show(tasks)
            n = input("Task number: ").strip()
            if n.isdigit() and 1 <= int(n) <= len(tasks):
                tasks[int(n) - 1]["done"] = True
                save(tasks)
        elif choice == "4":
            show(tasks)
            n = input("Task number to delete: ").strip()
            if n.isdigit() and 1 <= int(n) <= len(tasks):
                tasks.pop(int(n) - 1)
                save(tasks)
        elif choice == "0":
            break
        else:
            print("Invalid choice.")

if __name__ == "__main__":
    main()
