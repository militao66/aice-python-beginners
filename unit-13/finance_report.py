
weekly_revenue = [12500, 17400, 12400.50, 14690.30, 15900.50, 62490, 90000.50]

import math

weeks_worked = len(weekly_revenue)
total_revenue = sum(weekly_revenue)
average_revenue = total_revenue / weeks_worked

print("---- Weekly Financial Report ----")
print(f" The total revenue for {weeks_worked} is {total_revenue:,.2f}")
print(f" We did an average of {math.ceil(average_revenue)} each week")

