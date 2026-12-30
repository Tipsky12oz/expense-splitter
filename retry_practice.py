import httpx
import time

API_URL = "https://jsonplaceholder.typicode.com/users/1"

max_attempts = 3

for attempt in range(1, max_attempts + 1):
    print("Попытка", attempt)
    try:
        response = httpx.get(API_URL, timeout=5.0)
        # response = httpx.Response(
        #     401,
        #     request=httpx.Request("GET", API_URL),
        # )
        response.raise_for_status()
    except httpx.HTTPStatusError as error:
        print("HTTP-ошибка:", error.response.status_code)
        if error.response.status_code not in (429, 500, 502, 503, 504):
            break
        if attempt < max_attempts:
            print("Повтор через", attempt, "сек.")
            time.sleep(attempt)
    else:
        print("Успех")
        break
    
    