


# ________________
payments = [
    {"id": 101, "amount": 120, "status": "paid"},
    {"id": 102, "amount": 80, "status": "failed"},
    {"id": 103, "amount": 200, "status": "paid"}
]
paid_amounts = {}

for payment in payments:
    if payment["status"] == "paid":
        paid_amounts[payment["id"]] = payment["amount"]
print(paid_amounts)

paid_amounts1 = {payment["id"]: payment["amount"] 
                for payment in payments 
                if payment["status"] == "paid"}
#total_amount = sum(paid_amounts)
print(paid_amounts1)
# print(sum(paid_amounts))
# print(sum(paid_amounts.values()))

# ________________
# prices = [10, 20, 30]

# doubled = {price: price *2 for price in prices}
# # doubled = {}
# # for price in prices:
# #     doubled[price] = price * 2

# print(doubled)

# ________________
# payments = [
#     {"amount": 120, "currency": "EUR"},
#     {"amount": 80, "currency": "USD"},
#     {"amount": 200, "currency": "EUR"}
# ]
# eur_amounts = [payment["amount"] for payment in payments if payment["currency"] == "EUR"]
# eur_total = sum(eur_amounts)
# print(eur_total)
# ________________
# expenses = [50, 120, 80, 200, 30]
# increased_expenses = [expense * 1.10 for expense in expenses if expense > 100]
# print(increased_expenses)

# ________________
# numbers = [10, 25, 30, 45, 50]
# big_numbers = [number for number in numbers if number > 30]
# print(big_numbers)

# ________________
# numbers = [2, 4, 6, 8]
# squared = [number**2 for number in numbers]
# #for number in numbers: #тот же результат
# #        squared.append(number**2) #тот же результат
# print(squared)
