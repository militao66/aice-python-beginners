
MIN_SCORE = 75.0
MAX_AGE = 25

score = float(input("Enter your exam score: "))
age = int(input("Enter your age: "))

if score >= MIN_SCORE and age <= MAX_AGE:

    print("Congratulations you have just qualified for the scholarship")


else:

    print("Ops you did not qualify")

