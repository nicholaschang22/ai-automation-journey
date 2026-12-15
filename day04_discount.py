order_total = 51
is_member = False
discount_rate = 0

if order_total > 50: 
    discount_rate += 0.10
if is_member:
    discount_rate += 0.05
  
discount = order_total * discount_rate
total = order_total - discount

print(f"{'Order:':<10}${order_total:.2f}")
print(f"{'Discount:':<10}{discount_rate * 100:.0f}%")
print(f"{'You save:':<10}-${discount:.2f}")
print(f"{'Pay:':<10}${total:.2f}")