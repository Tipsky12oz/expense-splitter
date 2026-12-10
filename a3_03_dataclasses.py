
from dataclasses import dataclass, asdict
import json


# ЭТАП 1. ОПИСЫВАЕМ МОДЕЛЬ ЗАДАЧИ
# @dataclass помогает создавать объекты с заранее известными полями.
# Type Hints подсказывают ожидаемые типы, но не проверяют их автоматически.

@dataclass
class Task:
    title: str       # Название задачи
    done: bool       # Выполнена? True / False
    priority: str    # Приоритет задачи


# ЭТАП 2. СОЗДАЁМ ОБЪЕКТЫ
# Task(...) создаёт объект (экземпляр класса Task).
# Аргументы передаются в порядке: title, done, priority.

task1 = Task("Выучить Python", False, "High")
task2 = Task("Сыграть на пианино", False, "High")

# Создаём обычный список, содержащий два объекта Task.
tasks = [task2, task1]

print("1. Список объектов:")
print(tasks)


# ЭТАП 3. ОБЪЕКТЫ -> СЛОВАРИ
# JSON не умеет напрямую сохранять объекты Task.
# Поэтому asdict() превращает каждый объект в обычный словарь.

tasks_data = []

for task in tasks:
    tasks_data.append(asdict(task))

# Было: Task("Выучить Python", False, "High")
# Стало: {"title": "Выучить Python", "done": False, "priority": "High"}

print("\n2. Список словарей:")
print(tasks_data)


# ЭТАП 4. СЛОВАРЬ -> ОБЪЕКТ
# Функция получает ОДИН словарь.
# Из словаря достаём значения по ключам.
# Task(...) создаёт новый объект, return возвращает его.

def from_dict(data):
    return Task(
        data["title"],
        data["done"],
        data["priority"]
    )


# Проверяем на первом словаре из списка.
restored_task = from_dict(tasks_data[0])

print("\n3. Один восстановленный объект:")
print(restored_task)


# ЭТАП 5. ВОССТАНАВЛИВАЕМ ВЕСЬ СПИСОК ОБЪЕКТОВ
# for перебирает каждый словарь из tasks_data.
# from_dict() превращает его в объект Task.
# append() добавляет объект в новый список.

restored_tasks = []

for task_data in tasks_data:
    restored_tasks.append(from_dict(task_data))

print("\n4. Восстановленный список объектов:")
print(restored_tasks)


# ЭТАП 6. СОХРАНЯЕМ СЛОВАРИ В JSON
# "w" — режим записи, перезаписывает существующий файл.
# json.dump() — записывает данные Python в JSON-файл.
# ensure_ascii=False — сохраняет кириллицу обычными буквами.
# indent=3 — отступы по 3 пробела для читаемости.
# -> None — функция не возвращает результат через return.

def save_tasks(tasks_data: list[dict[str, str | bool]]) -> None:
    with open("data/dataclass_tasks.json", "w", encoding="utf-8") as file:
        json.dump(tasks_data, file, ensure_ascii=False, indent=3)


save_tasks(tasks_data)


# ЭТАП 7. ЧИТАЕМ JSON ОБРАТНО
# "r" — режим чтения.
# json.load(file) — читает JSON и создаёт данные Python.
# Пока получаем СПИСОК СЛОВАРЕЙ, не объекты Task.

def load_tasks() -> list[dict[str, str | bool]]:
    with open("data/dataclass_tasks.json", "r", encoding="utf-8") as file:
        return json.load(file)


loaded_data = load_tasks()

print("\n5. Данные, прочитанные из JSON:")
print(loaded_data)


# ЭТАП 8. СЛОВАРИ ИЗ JSON -> ОБЪЕКТЫ TASK
# Каждый словарь по очереди передаём функции from_dict().
# Полученные объекты складываем в список loaded_tasks.

loaded_tasks = []

for task_data in loaded_data:
    loaded_tasks.append(from_dict(task_data))

print("\n6. Объекты, восстановленные из JSON:")
print(loaded_tasks)


# ИТОГОВАЯ ЦЕПОЧКА:
#
# Объекты Task
#      |
#    asdict()
#      |
# Список словарей
#      |
#   json.dump()
#      |
#   JSON-файл
#      |
#   json.load()
#      |
# Список словарей
#      |
#   from_dict()
#      |
# Объекты Task
