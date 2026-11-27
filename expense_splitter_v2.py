def calculate_total(bill, tip_percent):
    tip_amount = bill * tip_percent / 100
    return bill + tip_amount

def get_bill():
    bill = float(input("Amount in bill: "))
    return bill

def get_tip():
    tip_percent = float(input("tip percent: "))
    return tip_percent

def get_people():
    people = int(input("Amount people: "))
    return people

def calculate_per_person(total, people):
    return total / people

def main():
    bill = get_bill()
    tip_percent = get_tip()
    people = get_people()
    if people <= 0:
        print("Number of people must be greater than 0")

    elif tip_percent < 0:
        print("Tips must be greater than or equal to 0")

    elif bill < 0:
        print("Amount must be greater than 0")

    else:
        total = calculate_total(bill, tip_percent)
        per_person = calculate_per_person(total, people)
        print(f"Bill: €{bill:.2f}, Tip: {tip_percent:.2f}%, People: {people}")
        print(f"Total: €{total:.2f}, Per person: €{per_person:.2f}")
main()