product = "Coffee"
price = 3.5
qty = int(input("Qty: "))
subtotal = price * qty
discount_rate = 0.10
discount = subtotal * discount_rate
tax_rate = 0.11
tax = (subtotal - discount) * tax_rate
total = subtotal - discount + tax

print(f"{'Product:':<10}{product}")
print(f"{'Qty:':<10}{qty}")
print(f"{'SubTotal:':<10}${subtotal:.2f}")
print(f"{'Discount:':<10}-${discount:.2f}")
print(f"{'Tax:':<10}${tax:.2f}")
print(f"{'Total:':<10}${total:.2f}")
