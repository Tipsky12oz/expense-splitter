import httpx

response = httpx.get("https://jsonplaceholder.typicode.com/users/1")
print(response.status_code)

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