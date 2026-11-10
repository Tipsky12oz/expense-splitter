age = int(input("your age: "))
payment_status = input("Payment status: ")
if age < 18:
    print("Denied: underage")
elif payment_status != "paid":
    print("Denied: payment required")
elif age > 65:
    print("Manual review")
else:
    print("Allowed")