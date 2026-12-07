import json

# tasks = [
#     {"title": "Проснуться", "done": False},
#     {"title": "Умыться", "done": False},
#     {"title": "Выпить кофа", "done": True}
# ]

# new_task = input("Какую задачу добавить? ").strip()
# if new_task:
#     tasks.append({"title": new_task, "done": False})
# else:
#     print("Нужна задача!")
# for number, task in enumerate(tasks, start=1) :
#     if task["done"] == False:
#         print(number, task["title"],"— Не выполнено" )
#     else:
#         print(number, task["title"],"— Выполнено" )

# number_done = int(input("Что вы уже сделали? "))
# index = number_done - 1
# tasks[index]["done"] = True
# for number, task in enumerate(tasks, start=1) :
#     if task["done"] == False:
#         print(number, task["title"],"— Не выполнено" )
#     else:
#         print(number, task["title"],"— Выполнено" )


# number_delete = int(input("Что вы хотите удалить? "))
# index_delete = number_delete - 1
# tasks.pop(index_delete)
# for number, task in enumerate(tasks, start=1) :
#     if task["done"] == False:
#         print(number, task["title"],"— Не выполнено" )
#     else:
#         print(number, task["title"],"— Выполнено" )

def show_menu():
    print("1. Посмотреть задачи")
    print("2. Добавить задачу")
    print("3. Завершить задачу")
    print("4. Удалить задачу")
    print("0. Выход")
# show_menu()

def list_tasks():
    print("Список задач")
    for number, task in enumerate(tasks, start=1) :
        if task["done"] == False:
            print(number, task["title"],"— Не выполнено" )
        else:
            print(number, task["title"],"— Выполнено" )

def add_task():
    new_task = input("Какую задачу добавить? ").strip()
    if new_task:
        tasks.append({"title": new_task, "done": False})
    else:
        print("Нужна задача!")

def save_tasks():
    with open("data/tracker_tasks.json", "w", encoding="utf-8") as file:
        json.dump(tasks, file, ensure_ascii=False, indent=2)

def read_tasks():
    try:
        with open("data/tracker_tasks.json", "r", encoding="utf-8") as file:
            return json.load(file)
    except FileNotFoundError:
        return []
    except json.JSONDecodeError:
        print("Ошибка! JSON повреждён.")
        raise SystemExit(1)

def complete_task():
    try:
        number_done = int(input("Что вы уже сделали? "))
        index = number_done - 1
        if 0 <= index < len(tasks):
            tasks[index]["done"] = True
        else:
            print("Такой задачи нет")   
    except ValueError:
        print("Введите номер задачи!")
        return 

def delete_task():
    try:
        number_delete = int(input("Что вы хотите удалить? "))
        index_delete = number_delete - 1
        if 0 <= index_delete < len(tasks):
            tasks.pop(index_delete)
        else:
            print("Такой задачи нет")   
    except ValueError:
        print("Введите номер задачи!")
        return 

tasks = read_tasks()

while True:
    show_menu()
    try:
        action = int(input("Какое действие совершить? "))
    except ValueError:
        print("Введите номер действия!")
        continue
    if action == 1:
        list_tasks()
    elif action == 2:
        add_task()
        save_tasks()
        list_tasks()
    elif action == 3:
        complete_task()
        save_tasks()
        list_tasks()
    elif action == 4:
        delete_task()
        save_tasks()
        list_tasks()
    elif action == 0:
        print("До свидания!")
        break

