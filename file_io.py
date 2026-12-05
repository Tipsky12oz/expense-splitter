from pathlib import Path #pathlib — встроенный модуль Python для работы с файлами и папками.

folder = Path("data") #Path("data") — указываем путь к папке data.
folder.mkdir(exist_ok=True)  #.mkdir() — создаёт папку.
print(folder.exists()) #.exists() — проверяем, существует ли она. print() — выводим True или False.
file = folder / "tasks.txt" #Здесь / соединяет путь к папке с именем файла, а write_text() записывает текст.
#file.write_text("\n".join(["Выучить Python", "Разобраться с JSON", "Создать приложение"]), encoding="utf-8") #write_text() — записывает этот текст в файл.  "\n".join(tasks) — превращает список в текст с переносами строк.
content = file.read_text(encoding="utf-8") #read_text()— читает содержимое файла.

loaded_tasks = content.splitlines()#.splitlines()
if "Повторить pathlib" not in loaded_tasks:
    loaded_tasks.append("Повторить pathlib")
if "Изучить JSON" not in loaded_tasks:
    loaded_tasks.append("Изучить JSON")
file.write_text("\n".join(loaded_tasks), encoding="utf-8")
print(file.read_text(encoding="utf-8"))