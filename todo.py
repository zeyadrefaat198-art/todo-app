import json
import os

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
        print("مفيش مهام لسه.")
        return
    for i, t in enumerate(tasks, 1):
        mark = "✅" if t["done"] else "⬜"
        print(f"{i}. {mark} {t['title']}")

def main():
    tasks = load()
    while True:
        print("\n1) اعرض المهام")
        print("2) أضف مهمة")
        print("3) علّم مهمة كخلصت")
        print("4) امسح مهمة")
        print("0) خروج")
        choice = input("اختار: ").strip()

        if choice == "1":
            show(tasks)
        elif choice == "2":
            title = input("اكتب المهمة: ").strip()
            if title:
                tasks.append({"title": title, "done": False})
                save(tasks)
                print("تمت الإضافة.")
        elif choice == "3":
            show(tasks)
            n = input("رقم المهمة: ").strip()
            if n.isdigit() and 1 <= int(n) <= len(tasks):
                tasks[int(n) - 1]["done"] = True
                save(tasks)
        elif choice == "4":
            show(tasks)
            n = input("رقم المهمة اللي تتمسح: ").strip()
            if n.isdigit() and 1 <= int(n) <= len(tasks):
                tasks.pop(int(n) - 1)
                save(tasks)
        elif choice == "0":
            break
        else:
            print("اختيار غلط.")

if __name__ == "__main__":
    main()
