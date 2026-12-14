products = [
    {"name": "Coffee", "price": 3.5, "qty": 12},
    {"name": "Bagel", "price": 2.25, "qty": 6},
    {"name": "Juice", "price": 4, "qty": 3}
    ]

subtotal = 0
for item in products:
    line_total = item["price"] * item["qty"]
    print(f"{item["name"]:<10}{item["qty"]} x ${item["price"]:.2f} = ${line_total:.2f}")   
    subtotal += line_total
print(f"{'Subtotal:':<10}${subtotal:.2f}")

discount_rate = 0.10
tax_rate = 0.11
discount = subtotal * discount_rate
tax = (subtotal - discount) * tax_rate
total = subtotal - discount + tax

print(f"{'Discount:':<10}-${discount:.2f}")
print(f"{'Tax:':<10}${tax:.2f}")
print(f"{'Total:':<10}${total:.2f}")
