expenses = [500, 800, 200, 1500, 100]
minimum = expenses[0]
for expense in expenses: # Перебираем числа
    if expense < minimum:    # Проверяем число
        minimum = expense # Обновляем максимум
print(minimum)

expenses = [500, 800, 200, 1500, 100]
maximum = expenses[0]
for expense in expenses: # Перебираем числа
    if expense > maximum:    # Проверяем число
        maximum = expense # Обновляем максимум
print(maximum)
        
# ___________________________________
# while True:
#     print("1 - Say hello")
#     print("0 - Exit")

#     choice = input("Choose an option: ")

#     if choice == "0":
#         break
#     if choice == "1":
#         print("Hello")
#     else:
#         print("Unknown command")   
#________________________________________
# for number in [1, 2, 3, 4, 5]:
#     if number == 3:
#         continue # пропускает оставшиеся действия текущего прохода, но цикл продолжается.

#     print(number)
#_____________________________
# count = 1
# while count <= 10:
#     print(count)
#     if count == 3:
#       break # нам нужно остановить цикл раньше, даже если условие while ещё истинно
#     count = count + 1

#_________________________________________________
# count = 10

# while count >= 2: # while — повторяет действия, пока условие остаётся True
#     print(count)
#     count = count - 2
#_________________________________________________
# expenses = [50, 100, 200, 150]

# count = 0 
# for expense in expenses: # for обычно перебирает элементы коллекции.
#     if expense > 100: #перечисляем то что больше 100
#         count = count + 1
# print(count)

# expenses = [50, 100, 200, 150]

# total = 0
# for expense in expenses:
#     if expense > 100:
#         total = total + expense
#     # if expense < 100:
#     #     total = total + 0
# print(total)
