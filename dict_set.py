payment_counts = {}
payment_counts["EUR"] = payment_counts.get("EUR", 0) + 1
payment_counts["USD"] = payment_counts.get("USD", 0) + 1
payment_counts["EUR"] = payment_counts.get("EUR", 0) + 1
payment_counts["GBP"] = payment_counts.get("GBP", 0) + 1
payment_counts["USD"] = payment_counts.get("USD", 0) + 1
print(payment_counts) 

# payment_counts = {"EUR": 3}
# payment_counts["USD"] = payment_counts.get("USD", 0) + 1
# print(payment_counts)

#________________________________
# print("EUR")                  # EUR
# print(payment_counts["EUR"])  #не к названию ключа, а к значению
# print(payment_counts)         # {'EUR': 4}

# currencies = ["EUR", "USD", "EUR", "GBP", "USD", "JPY"]
# unique_currencies = set(currencies) #выведет только уникальные
# print(len(unique_currencies)) #количество уникальных
# print("JPY" in unique_currencies) #есть ли такая в уникальных

#пример с словарем:
# payment = {
#     "amount": 150,
#     "currency": "EUR",
#     "status": "pending"
# }
# payment["status"] = "paid" #если такая есть, то заменит
# payment["payment_id"] = 12345 #если нет, создаст
# print(payment)

# ===== DICT — СЛОВАРИ =====
#print(payment.items()) --выводит пары ключ–значение в специальном представлении dict_items.
# {} — создание словаря
# "key": value — пара «ключ: значение»

# dict["key"] — получить значение по ключу
# dict["key"] = value — изменить значение или добавить новый ключ

# dict.get("key") — получить значение; если ключа нет, вернёт None
# dict.get("key", 0) — получить значение; если ключа нет, вернёт 0

# "key" in dict — проверить наличие ключа (True / False)
# "key" not in dict — проверить отсутствие ключа (True / False)

# dict.keys() — получить все ключи
# dict.values() — получить все значения
# dict.items() — получить пары «ключ — значение»

# del dict["key"] — удалить ключ вместе с его значением
# len(dict) — узнать количество пар «ключ — значение»