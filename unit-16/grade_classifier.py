
score = float(input("Enter the student score: "))

if score >= 90:

    grade = "A"

elif score >= 80:
    grade = "B"

elif score >= 70:
    grade = "C"

elif score >= 60:
    grade = "D"

else:
    grade = "F"


print(f"Final Grade: {grade}")

