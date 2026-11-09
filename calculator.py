price = float(input("Enter price: "))
quantity = int(input("Enter quantity: "))
subtotal = price * quantity
print (f"Subtotal: {subtotal}")
discount_percent = float(input("Enter discount percent: "))
discount_amount = subtotal * discount_percent / 100
after_discount = subtotal - discount_amount
print (f"After discount: {after_discount}")
tax_percent = float(input("Enter tax percent: "))
tax_amount = after_discount * tax_percent / 100
after_tax = after_discount + tax_amount
print (f"After tax: {after_tax}")