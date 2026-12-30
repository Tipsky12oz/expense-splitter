import httpx
import json

API_URL = "https://jsonplaceholder.typicode.com/users"
def normalize_user(user):
    normalized_users = {
        "customer_id": user["id"],
        "customer_name": user["name"],
        "email": user["email"],
        "company": user["company"]["name"],
        "city": user["address"]["city"],
    }
    return normalized_users

try:
    response = httpx.get(
        API_URL,
        timeout=5.0,
    )
except httpx.TimeoutException:
    print("Время ожидания истекло")
except httpx.HTTPStatusError as error:
    print("Шеф, всё пропало, там код", error.response.status_code)
except httpx.RequestError:
    print("Сетевая ошибка")
else:
    users = response.json()


normalized_users = []

for user in users:
    normalized_users.append(normalize_user(user))

with open("users.json", "w", encoding="utf-8") as file:
    json.dump(normalized_users, file, ensure_ascii=False, indent=2)
print(response.json())
print(normalized_users)
print(len(normalized_users))
