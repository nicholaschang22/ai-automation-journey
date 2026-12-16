import json

with open("orders.json") as f:
    orders = json.load(f)

grand_total = 0
for order in orders:
    line_total = order["price"] * order["qty"]
    print(f"{order["item"]:<10}{order["qty"]} x ${order["price"]:.2f} = ${line_total:.2f}")
    grand_total += line_total 

print(f"Grand Total: ${grand_total:.2f}")