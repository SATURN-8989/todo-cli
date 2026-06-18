import sys
from todo.commands import add_task, list_tasks, mark_done, remove_task

def main():
    if len(sys.argv) < 2:
        print("Usage: todo <add|list|done|remove> [args]")
        print("Пример: python main.py add 'Купить хлеб'")
        return

    cmd = sys.argv[1]

    if cmd == "add":
        if len(sys.argv) < 3:
            print("Укажите название задачи!")
            return
        add_task(sys.argv[2])
    elif cmd == "list":
        list_tasks()
    elif cmd == "done":
        if len(sys.argv) < 3:
            print("Укажите ID задачи!")
            return
        mark_done(int(sys.argv[2]))
    elif cmd == "remove":
        if len(sys.argv) < 3:
            print("Укажите ID задачи!")
            return
        remove_task(int(sys.argv[2]))
    else:
        print(f"Неизвестная команда: {cmd}")

if __name__ == "__main__":
    main()
