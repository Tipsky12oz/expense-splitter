transactions = [
    {"user": "Timur", "category": "Food", "amount": 50},
    {"user": "Anna", "category": "Transport", "amount": 30},
    {"user": "Max", "category": "Entertainment", "amount": 80},
    {"user": "Timur", "category": "Transport", "amount": 20},
    {"user": "Anna", "category": "Food", "amount": 70},
    {"user": "Max", "category": "Food", "amount": 40},
    {"user": "Timur", "category": "Entertainment", "amount": 100},
    {"user": "Anna", "category": "Transport", "amount": 25}
]
category_totals = {}
for transaction in transactions:
    category_totals[transaction["category"]] = category_totals.get(transaction["category"], 0) + transaction["amount"]
print("Суммы по каждой категории: ",category_totals)

unique_users = set()
for transaction in transactions:
    unique_users.add(transaction["user"])
print("Уникальные пользователи: ",unique_users)


top_category = None
max_total = 0

for category in category_totals:
    if max_total < category_totals[category]:
        top_category = category
        max_total = category_totals[category]

print("Top category:", top_category)
print("Total:",max_total)













# for transaction in transactions:
#     if transaction["category"] == "Food":
#         category_totals[transaction["category"]] = transaction["amount"]

# category_totals = {transaction["amount"] for transaction in transactions if transaction["category"] == "Food"}
#  category_totals = {
#     "Food": sum{transaction["category"]: transaction["amount"] 
#                 for transaction in transactions 
#                 if transaction["category"] == "Food"},}