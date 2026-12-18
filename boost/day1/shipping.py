weight = float(input("Input Weight KG? "))
express = input("y/n ? ")
price = 5
if weight > 1:
    price = price + ((weight - 1) * 2)
if express == "y":
    price = price * 2
print(f"Shipping: ${price:.2f}")