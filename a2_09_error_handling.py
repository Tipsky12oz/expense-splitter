try:
    age = int(input("Сколько тебе лет? "))
    if age < 0:
        raise ValueError("Возраст не может быть отрицательным")
except ValueError as error:
    print(f"Ошибка: {error}")
else:
    print(f"Тебе {age} лет")
finally:
    print("Проверка завершена")

# import json
# with open("data/broken.json", "w", encoding="utf-8") as file:
#     file.write("банан")
# try:
#     with open("data/broken.json", "r", encoding="utf-8") as file:
#         tasks = json.load(file)
# except FileNotFoundError:
#     print("Файл не найден!")
# except json.JSONDecodeError:
#     print("Ошибка! JSON повреждён.")
# else:
#     print("JSON успешно прочитан!")