from utils import line_total, money, load_orders

orders = load_orders("orders.json")

total_sales = 0
top_item = ""
top_sales = 0 

for item in orders:
    amount = line_total((item["price"]), (item["qty"]))
    total_sales += amount
    if amount > top_sales:
        top_sales = amount
        top_item = (item["item"])

print(f"Total Sales: ${total_sales:.2f}")
print(top_item, top_sales)

with open("report.txt", "w") as f:
    f.write("Sales Report\n")
    f.write(f"{'Total Sales:':<10} {money(total_sales)}\n")
    f.write(f"{'Top item:':<10} {top_item} {money(top_sales)}")