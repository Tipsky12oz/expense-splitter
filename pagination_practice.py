import httpx

API_URL = "https://jsonplaceholder.typicode.com/users"
all_users = []
max_pages = 20
for page in range(1, max_pages + 1):
    try:
        new_users = httpx.get(
            API_URL,
            timeout = 5.0,
            params = {
                "_page": page,
                "_limit": 3,
        },
        )
        new_users.raise_for_status()
    except httpx.TimeoutException:
        print("Время ожидания истекло")
        break
    except httpx.HTTPStatusError as error:
        print("Шеф, всё пропало, там код", error.response.status_code)
        break
    except httpx.RequestError:
        print("Сетевая ошибка")
        break
    else:
        users = new_users.json()

        if not users:
            break
        all_users.extend(users)

print(len(all_users))