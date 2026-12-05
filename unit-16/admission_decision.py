
age = int(input("Candidate should please enter thier age: "))
gpa = float(input("Enter your gpa: "))
laptop_input = input("Does the candidate have a laptop? (yes/no): ").strip().lower()

has_laptop = True if laptop_input == "yes" else False

if age>= 16 and gpa>= 3.5 and has_laptop:

    decision = "Admitted - Full Acceptance"

elif age>=16 and (gpa>=3.0 or has_laptop):

    decision = "Waitlisted - Conditional Review"

else:

    decision = "Rejected - Does not meet the criteria"

print(f"\nAdmission status: {decision}")



