from todo.storage import load_tasks, save_tasks

def add_task(title):
    tasks = load_tasks()
    task_id = max([t["id"] for t in tasks], default=0) + 1
    new_task = {"id": task_id, "title": title, "done": False}
    tasks.append(new_task)
    save_tasks(tasks)
    print(f"Задача [{task_id}] Добавлена")

def list_tasks():
    tasks = load_tasks()
    if not tasks:
        print("Список пуст")
        return
    for t in tasks:
        mark = "[x]" if t["done"] else "[ ]"
        print(f"{mark} {t['id']}: {t['title']}")

def mark_done(task_id):
    tasks = load_tasks()
    for t in tasks:
        if t["id"] == task_id:
            t["done"] = True
            save_tasks(tasks)
            print(f"[{task_id}] Выполнено")
            return
    print(f"Задача {task_id} не найдена")

def remove_task(task_id):
    tasks = load_tasks()
    filtered_tasks = [t for t in tasks if t["id"] != task_id]
    if len(filtered_tasks) == len(tasks):
        print(f"Задача {task_id} не найдена")
        return
    save_tasks(filtered_tasks)
    print(f"[{task_id}] Удалена")
