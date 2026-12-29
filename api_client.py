import httpx

try:
    response = httpx.get(
        "https://jsonplaceholder.typicode.com/users/1",
        timeout=5.0,
    )
    response.raise_for_status()
except httpx.TimeoutException:
    print("Время ожидания истекло")
except httpx.HTTPStatusError as error:
    print("Шеф, всё пропало, там код", error.response.status_code)
except httpx.RequestError:
    print("Сетевая ошибка")
else:
    user = response.json()
    print(user["name"])

params = {"userId": 1, "id": 3}
response = httpx.get(
    "https://jsonplaceholder.typicode.com/posts",
    params=params,
)
print(response.status_code)
posts = response.json()
print(len(posts))
print(response.url)

params = {"postId": 3}
response = httpx.get(
    "https://jsonplaceholder.typicode.com/comments",
    params=params,
)
print(response.status_code)
comments = response.json()
print(len(comments))
print(response.url)

print(response.headers.get("content-type"))

customer = {
    "id": 42,
    "name": "Timur",
    "contact": {
        "email": "timur@example.com",
        "phone": "+35799999999"
    },
    "company": {
        "name": "Acme Ltd",
        "address": {
            "city": "Limassol"
        }
    }
}

another_customer = {
    "id": 99,
    "name": "Alex",
    "contact": {
        "email": "alex@example.com",
        "phone": "+35799999999"
    },
    "company": {
        "name": "Acme Ltd",
        "address": {
            "city": "Limassol"
        }
    }
}

def normalize_customer(customer):
    normalized_customer = {
        "customer_id": customer["id"],
        "customer_name": customer["name"],
        "email": customer["contact"]["email"],
        "company": customer["company"]["name"],
        "city": customer["company"]["address"]["city"],
    }

    return normalized_customer
result = normalize_customer(another_customer)
print(result)

result = normalize_customer(customer)
print(result)