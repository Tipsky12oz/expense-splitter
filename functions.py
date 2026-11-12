def calculate_subtotal(price, quantity):
    return price * quantity
subtotal = calculate_subtotal(25, 4)
def calculate_after_discount(subtotal, discount_percent):
    discount_amount = subtotal * discount_percent / 100
    return subtotal - discount_amount
after_discount = calculate_after_discount(subtotal, 100)
def calculate_after_tax(after_discount, tax_percent):
    tax_amount = after_discount * tax_percent / 100
    return after_discount + tax_amount
after_tax = calculate_after_tax(after_discount, 0)
print(after_tax)