import os

api_key = os.getenv("API_KEY")

if not api_key:
    print("нет ключа")
else:
    print("API_KEY найден")