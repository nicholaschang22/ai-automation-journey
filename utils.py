import json

def line_total(price, qty):
    return price * qty

def discount_rate(order_total, is_member):
    rate = 0
    if order_total > 50:
        rate += 0.10
    if is_member:
        rate += 0.05
    return rate
    
def money(amount):
    return f"${amount:.2f}"

def load_orders(path):
    with open(path) as f:        
        orders = json.load(f)    
    return orders                

if __name__ == "__main__":
    print(line_total(3.50, 12))
    print(discount_rate(50, False))
    print(discount_rate(51, True))
    print(money(42))
    print(len(load_orders("orders.json")))