import json
import csv

fieldnames = [
    "customer_id",
    "customer_name",
    "email",
    "company",
    "city",
]

with open("users.json", "r", encoding="utf-8") as herpoymi:
    users = json.load(herpoymi)
print(len(users))

users.append({
    "customer_id": 999,
    "customer_name": None,
    "email": "test@example.com",
    "company": "Test Ltd",
    "city": "Limassol",
})

valid_users = []
skipped_users = []

for user in users:
    if user.get("customer_id") is None or user.get("customer_name") is None:
        skipped_users.append(user)
    else:
        valid_users.append(user)

with open("users.csv", "w", encoding="utf-8", newline="") as file:
    writer = csv.DictWriter(file, fieldnames=fieldnames)
    writer.writeheader()
    writer.writerows(valid_users)

print("Fetched:", len(users))
print("Saved:", len(valid_users))
print("Skipped:", len(skipped_users))