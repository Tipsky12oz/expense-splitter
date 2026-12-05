import json

# tasks = [
#     {"title": "Выучить Python", "done": False},
#     {"title": "Разобраться с JSON", "done": True}
# ]
#print(json.dumps(tasks, ensure_ascii=False, indent=2))


# open() — открывает файл.
# "w" — режим записи.
# json.dump() — сохраняет данные Python в JSON-файл.
# with — автоматически закрывает файл после записи.
# with open("data/tasks.json", "w", encoding="utf-8") as file:  
#     json.dump(tasks, file, ensure_ascii=False, indent=2)

# "r" — режим чтения.
# json.load(file) — превращает содержимое JSON-файла обратно в данные Python.
with open("data/tasks.json", "r", encoding="utf-8") as file:
    loaded_tasks = json.load(file)
    
#loaded_tasks.insert(0,{"title": "Изучить API", "done": False})
if not any(task["title"] == "Изучить API" for task in loaded_tasks):
    loaded_tasks.insert(0, {"title": "Изучить API", "done": False})
with open("data/tasks.json", "w", encoding="utf-8") as file:  
    json.dump(loaded_tasks, file, ensure_ascii=False, indent=2)
print(json.dumps(loaded_tasks, ensure_ascii=False, indent=2))