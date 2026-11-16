def calculate_total(bill, tip_percent):
    tip_amount = bill * tip_percent / 100
    return bill + tip_amount

def calculate_per_person(total, people):
    return total / people


bill = float(input("Amount in bill: "))
tip_percent = float(input("What percent of tip u want to give: "))
people = int(input("How many of you: "))
if people <= 0:
    print("Number of people must be greater than 0")

elif tip_percent < 0:
    print("Tips must be greater than or equal to 0")

elif bill < 0:
        print("Amount must be greater than 0")

else:
    # сюда попадём только если обе проверки прошли
    total = calculate_total(bill, tip_percent)
    per_person = calculate_per_person(total, people)

    print(f"Total: €{total:.2f}")
    print(f"Each person pays: €{per_person:.2f}")