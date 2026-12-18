score = int(input("Your score: "))

if score >= 90:
    grade = "A"
elif score >= 75:
    grade = "B"
elif score >= 60:
    grade = "C"
else:
    grade = "Retake"
print(f"Score {score} → {grade}")
