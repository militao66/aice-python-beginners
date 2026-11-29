
total_group = 125
no_of_groups = 6

if total_group % 2 == 0:
    print("The Total number of group is even")
else:
    print("It is odd")

per_group = total_group // no_of_groups
leftover = total_group % no_of_groups
print(f" There are {per_group}")
print(f"leftover without a group {leftover}")

