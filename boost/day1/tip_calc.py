bill = float(input("Input the bill? "))
tip = int(input("Input tips "))
people = int(input("People? "))

tips = bill/100 * tip
total = bill + tips
each = total / people
tip_label = f"Tip ({tip}%):"


print(f'{"Bill:":<12} ${bill:.2f}')
print(f'{tip_label:<12} ${tips:.2f}')
print(f'{"Total:":<12} ${total:.2f}')
print(f'{"Per person:":<12} ${each:.2f}')

if tip > 20:
    print("Generous! 🙌")