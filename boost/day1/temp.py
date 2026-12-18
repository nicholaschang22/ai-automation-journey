temp_c = float(input("Temperature at C "))
temp_f = temp_c * 9/5 + 32

if temp_c < 0:
    print("Freezing 🥶")
elif temp_c > 30:
    print("Hot 🔥")
else:
    print("Nice 😎")

print(f"{temp_c:.1f}°C = {temp_f}°F")
