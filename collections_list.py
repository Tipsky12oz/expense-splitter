#shopping_list = ["milk", "bread", "eggs"]
#shopping_list.append("cheese")
#shopping_list.remove("bread")
#print(len(shopping_list))
#fixed_prices = (10, 20, 30)
#print(fixed_prices[1])

#expenses = [120, 50, 80]
#kolichestvo = len(expenses)
#summa = expenses[0] + expenses[1] + expenses[2]
#average = summa / kolichestvo
#print(average)

#expenses = [120, 80, 50]
#maximum = expenses[0]
#if expenses[1] > maximum: 
#    maximum = expenses[1]
#if expenses[2]> maximum:
#    maximum = expenses[2]
#print(maximum)

def find_maximum(expenses):
    maximum = expenses[0]
    if expenses[1] > maximum: 
        maximum = expenses[1]
    if expenses[2]> maximum:
        maximum = expenses[2]
    return maximum

def find_minimum(expenses):
    minimum = expenses[0]
    if expenses[1] < minimum: 
        minimum = expenses[1]
    if expenses[2]< minimum:
        minimum = expenses[2]
    return minimum

def find_average(expenses):
    kolichestvo = len(expenses)
    summa = expenses[0] + expenses[1] + expenses[2]
    average = summa / kolichestvo
    return average

def main():
    expenses = [300, 100, 200]
    maksimalka = find_maximum(expenses)
    minimalka = find_minimum(expenses)
    average = find_average(expenses)
    print(f"Максимальная телега {maksimalka}, Минимальная пижня {minimalka}, Средний жмекс {average}")
main()