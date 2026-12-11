import json


def show_menu() -> None:
    print("-----------------------")
    print("1. Посмотреть задачи")
    print("2. Добавить задачу")
    print("3. Завершить задачу")
    print("4. Удалить задачу")
    print("0. Выход")
    print("-----------------------")


def list_tasks(tasks: list[dict[str, str | bool]]) -> None:
    print("Список задач")
    for number, task in enumerate(tasks, start=1):
        if task["done"] == False:
            print(number, task["title"], "— Не выполнено")
        else:
            print(number, task["title"], "— Выполнено")


def add_task(new_task: str, tasks: list[dict[str, str | bool]]) -> bool:
    if new_task:
        tasks.append({"title": new_task, "done": False})
        return True
    else:
        return False


def save_tasks(tasks: list[dict[str, str | bool]]) -> None:
    with open("data/tracker_tasks.json", "w", encoding="utf-8") as file:
        json.dump(tasks, file, ensure_ascii=False, indent=2)


def read_tasks() -> list[dict[str, str | bool]]:
    try:
        with open("data/tracker_tasks.json", "r", encoding="utf-8") as file:
            return json.load(file)
    except FileNotFoundError:
        return []
    except json.JSONDecodeError:
        print("Ошибка! JSON повреждён.")
        raise SystemExit(1)


def ask_task_number(question: str) -> int | None:
    try:
        return int(input(question))
    except ValueError:
        print("Введите номер задачи!")
        return None


def complete_task(tasks: list[dict[str, str | bool]], number_done: int | None) -> bool:
    if number_done is None:
        return False
    index = number_done - 1
    if 0 <= index < len(tasks):
        tasks[index]["done"] = True
        return True
    else:
        print("Такой задачи нет")
        return False


def delete_task(tasks: list[dict[str, str | bool]], number_delete: int | None) -> bool:
    if number_delete is None:
        return False
    index_delete = number_delete - 1
    if 0 <= index_delete < len(tasks):
        tasks.pop(index_delete)
        return True
    else:
        print("Такой задачи нет")
        return False


def main() -> None:
    tasks = read_tasks()
    while True:
        show_menu()
        try:
            action = int(input("Какое действие совершить? "))
        except ValueError:
            print("Введите номер действия!")
            continue
        if action == 1:
            list_tasks(tasks)
        elif action == 2:
            added = add_task(input("Какую задачу добавить? ").strip(), tasks)
            if added:
                save_tasks(tasks)
                list_tasks(tasks)
            else:
                print("Нужна задача!")
        elif action == 3:
            number_done = ask_task_number("Что вы уже сделали? ")
            completed = complete_task(tasks, number_done)
            if completed:
                save_tasks(tasks)
                list_tasks(tasks)
        elif action == 4:
            number_delete = ask_task_number("Что вы хотите удалить? ")
            deleted = delete_task(tasks, number_delete)
            if deleted:
                save_tasks(tasks)
                list_tasks(tasks)
        elif action == 0:
            print("До свидания!")
            break


if __name__ == "__main__":
    main()
